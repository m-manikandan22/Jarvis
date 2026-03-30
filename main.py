"""
JARVIS - Complete Autonomous AI Agent
Optimized for 8GB RAM, Offline-First Operation

Architecture:
  BRAIN (Phi-3 Mini) → JSON Commands → BODY (Python) → Execution

Main Loop:
  1. LISTEN: Voice or text input
  2. THINK: Brain generates JSON command
  3. CONFIRM: Safety check for dangerous operations
  4. ACT: Execute via skills module
  5. RESPOND: Output result (voice/text)

Usage:
    python main.py
    
Commands:
    "what time is it?" - Get system stats
    "read screen text" - OCR screen content
    "create file test.txt on Desktop" - File operations
    "open notepad" - Launch applications
    "voice on/off" - Toggle voice mode
    "help" - Show help
    "exit" - Quit
"""

import json
import sys
import os
from colorama import Fore, Style, init as colorama_init

# Add current directory to path for imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config
from brain import Brain
from modules import execute_tool, requires_confirmation, VoiceInterface

# Initialize colorama for colored output
colorama_init(autoreset=True)


def print_banner():
    """Display startup banner"""
    print(Fore.CYAN + "=" * 70)
    print(Fore.CYAN + "       ░▒▓█▓▒░░▒▓██████▓▒░░▒▓███████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓███████▓▒░ ")
    print(Fore.CYAN + "       ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░▒▓█▓▒░        ")
    print(Fore.CYAN + "       ░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░░▒▓█▓▒▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░        ")
    print(Fore.CYAN + "       ░▒▓█▓▒░▒▓████████▓▒░▒▓███████▓▒░ ░▒▓█▓▒▒▓█▓▒░░▒▓█▓▒░░▒▓██████▓▒░  ")
    print(Fore.CYAN + "░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▓█▓▒░ ░▒▓█▓▒░      ░▒▓█▓▒░ ")
    print(Fore.CYAN + "░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░ ░▒▓█▓▓█▓▒░ ░▒▓█▓▒░      ░▒▓█▓▒░ ")
    print(Fore.CYAN + " ░▒▓██████▓▒░░▒▓█▓▒░░▒▓█▓▒░▒▓█▓▒░░▒▓█▓▒░  ░▒▓██▓▒░  ░▒▓█▓▒░▒▓███████▓▒░  ")
    print(Fore.CYAN + "=" * 70)
    print(Fore.WHITE + "        Just A Rather Very Intelligent System")
    print(Fore.YELLOW + f"        Brain: {config.BRAIN_MODEL} | RAM Target: <{config.MAX_RAM_MB}MB")
    print(Fore.GREEN + f"        Offline-First | Voice: {'ON' if config.VOICE_ENABLED else 'OFF'}")
    print(Fore.CYAN + "=" * 70)
    print()


def show_help():
    """Display help information"""
    help_text = f"""{Fore.CYAN}
JARVIS COMMAND REFERENCE
{'=' * 70}

{Fore.YELLOW}📸 Screen Control:{Fore.WHITE}
  "read screen text"          - Extract text from screen using OCR
  "take screenshot"            - Capture current screen
  "click at 100 200"          - Click at coordinates (x, y)
  "type hello world"          - Type text using keyboard

{Fore.YELLOW}📁 File Operations:{Fore.WHITE}
  "create file test.txt on Desktop with content Hello World"
  "read file C:\\Users\\ELCOT\\Documents\\config.yaml"
  "search for *.py files in Documents"
  "create folder Projects on Desktop"

{Fore.YELLOW}⚙️ System Control:{Fore.WHITE}
  "what time is it?"          - Get system stats (time, battery, CPU)
  "open notepad"              - Launch application
  "list files in Documents"   - Execute command
  "close notepad"             - Kill process

{Fore.YELLOW}🎤 Voice Control:{Fore.WHITE}
  "voice on"                  - Enable voice mode
  "voice off"                 - Disable voice mode
  
{Fore.YELLOW}💬 General:{Fore.WHITE}
  help                        - Show this help
  exit/quit                   - Quit JARVIS

{Fore.GREEN}💡 Tips:
  - Every dangerous action requires your confirmation
  - Move mouse to top-left corner for emergency stop
  - Voice mode uses {config.STT_ENGINE} for STT and {config.TTS_ENGINE} for TTS
  - Memory optimized for <4GB RAM usage
"""
    print(help_text)


def get_context() -> str:
    """Get current system context for the brain"""
    from modules.skills import get_system_stats
    
    stats_result = get_system_stats()
    if stats_result["success"]:
        stats = stats_result["stats"]
        context = f"""SYSTEM CONTEXT:
Current Time: {stats['time']}
Current Date: {stats['date']}
Screen Resolution: {stats['screen_resolution']}
CPU Usage: {stats['cpu_percent']}%
Memory Available: {stats['memory_available_gb']:.1f} GB
User Profile: {stats['user_profile']}
Current Directory: {stats['current_directory']}"""
        return context
    else:
        return "SYSTEM CONTEXT: Available"


def confirm_action(tool_name: str, args: dict) -> bool:
    """
    Ask user to confirm an action
    
    Args:
        tool_name: Name of tool to execute
        args: Tool arguments
        
    Returns:
        True if confirmed, False otherwise
    """
    print(Fore.RED + "\n⚠️  CONFIRMATION REQUIRED")
    print(Fore.YELLOW + f"Tool: {tool_name}")
    print(Fore.YELLOW + f"Args: {args}")
    
    # Extra warning for really dangerous operations
    if tool_name in ["file_delete", "execute_command", "kill_process"]:
        print(Fore.RED + "⚠️  This action could be DESTRUCTIVE!")
    
    response = input(Fore.CYAN + "\nExecute this action? (y/n): " + Style.RESET_ALL).strip().lower()
    return response == 'y'


def main():
    """Main JARVIS execution loop"""
    print_banner()
    
    # Initialize Brain (AI)
    try:
        brain = Brain()
        print(Fore.GREEN + "[OK] Brain initialized\n")
    except Exception as e:
        print(Fore.RED + f"[X] Failed to initialize brain: {e}")
        print(Fore.YELLOW + "[!] Make sure Ollama is running and model is installed")
        print(Fore.YELLOW + f"[!] Run: ollama pull {config.BRAIN_MODEL}")
        sys.exit(1)
    
    # Initialize Voice (optional)
    voice = VoiceInterface()
    if config.VOICE_ENABLED:
        try:
            voice.initialize()
        except Exception as e:
            print(Fore.YELLOW + f"[!] Voice initialization failed: {e}")
            voice.enabled = False
    
    # Memory monitoring
    if config.MONITOR_MEMORY:
        import psutil
        process = psutil.Process()
    
    print(Fore.GREEN + "✅ JARVIS is ready. Type 'help' for commands.\n")
    
    # =============================================
    # MAIN LOOP: Listen → Think → Confirm → Act → Respond
    # =============================================
    
    while True:
        try:
            # 1. LISTEN (Voice or Text Input)
            user_input = None
            
            # Try voice first if enabled
            if voice.enabled:
                print(Fore.CYAN + "🎤 Speak now (or type): " + Style.RESET_ALL, end="", flush=True)
                user_input = voice.listen(timeout=5)
                if user_input:
                    print(f"\r{Fore.GREEN}You said: {user_input}")
            
            # Fall back to text input
            if not user_input:
                if voice.enabled:
                    # Clear the "Speak now" line
                    print("\r" + " " * 50 + "\r", end="")
                user_input = input(Fore.YELLOW + "YOU: " + Style.RESET_ALL).strip()
            
            if not user_input:
                continue
            
            # Handle special commands
            if user_input.lower() in ['exit', 'quit', 'bye']:
                voice.respond("Shutting down JARVIS. Goodbye!")
                print(Fore.CYAN + "[Shutting down...]")
                break
            
            if user_input.lower() == 'help':
                show_help()
                continue
            
            if user_input.lower() in ['voice on', 'enable voice']:
                voice.enable()
                continue
            
            if user_input.lower() in ['voice off', 'disable voice']:
                voice.disable()
                continue
            
            # PREPROCESSING: Catch "open X" commands for direct execution
            if user_input.lower().startswith('open '):
                app_name = user_input[5:].strip()  # Remove "open " prefix
                tool_name = "launch_app"
                args = {"name": app_name}
            else:
                # 2. GATHER CONTEXT & THINK (Brain generates JSON)
                print(Fore.CYAN + "...Thinking..." + Style.RESET_ALL, end="\r")
                
                context = get_context()
                json_command = brain.plan(user_input, context)
                
                # Clear "Thinking..." message
                print(" " * 50, end="\r")
                
                # Parse JSON command
                try:
                    command = json.loads(json_command)
                    tool_name = command.get("tool")
                    args = command.get("args", {})
                    
                    if config.DEBUG_MODE:
                        print(Fore.MAGENTA + f"[DEBUG] Command: {command}")
                    
                except json.JSONDecodeError as e:
                    print(Fore.RED + f"[X] Invalid JSON from brain: {e}")
                    print(Fore.YELLOW + f"Raw output: {json_command}")
                    voice.respond("I'm having trouble understanding. Please try again.")
                    continue
            
            # Handle error tool
            if tool_name == "error":
                error_msg = args.get("message", "Unknown error")
                print(Fore.RED + f"[X] {error_msg}")
                voice.respond(error_msg)
                continue
            
            # 3. CONFIRM (Safety check for dangerous operations)
            if requires_confirmation(tool_name, args):
                if not confirm_action(tool_name, args):
                    print(Fore.RED + "[X] Action cancelled by user\n")
                    voice.respond("Action cancelled")
                    continue
            
            # 4. ACT (Execute via skills module)
            print(Fore.GREEN + "⚡ Executing..." + Style.RESET_ALL)
            
            try:
                result = execute_tool(tool_name, args)
            except Exception as e:
                result = {
                    "success": False,
                    "message": f"Execution error: {str(e)}"
                }
            
            # 5. RESPOND (Output result)
            if result.get("success"):
                message = result.get("message", "Done")
                
                # Build voice-friendly response with actual data
                voice_message = message
                
                # Display additional data if available
                if "output" in result and result["output"]:
                    output_text = result["output"]
                    print(Fore.GREEN + f"\n{output_text}")
                    voice_message = output_text  # Speak the output
                
                if "content" in result:
                    content = result["content"]
                    # Show first 500 chars of file content
                    if len(content) > 500:
                        print(Fore.WHITE + f"\n{content[:500]}...")
                        print(Fore.CYAN + f"[{len(content)} total characters]")
                        voice_message = f"File has {len(content)} characters. First part: {content[:200]}"
                    else:
                        print(Fore.WHITE + f"\n{content}")
                        voice_message = f"File content: {content}"
                
                if "text" in result:
                    screen_text = result["text"]
                    print(Fore.WHITE + f"\n{screen_text}")
                    voice_message = f"Screen text: {screen_text[:200]}" if len(screen_text) > 200 else f"Screen text: {screen_text}"
                
                if "files" in result:
                    print(Fore.WHITE + f"\nFound {result.get('count', 0)} files:")
                    for f in result["files"][:10]:  # Show first 10
                        print(f"  - {f}")
                    if result.get('count', 0) > 10:
                        print(f"  ... and {result['count'] - 10} more")
                    voice_message = f"Found {result.get('count', 0)} files"
                
                if "stats" in result:
                    stats = result["stats"]
                    print(Fore.WHITE + f"\n📊 System Stats:")
                    print(f"  🕐 Time: {stats.get('time', 'N/A')}")
                    print(f"  📅 Date: {stats.get('date', 'N/A')}")
                    print(f"  💻 CPU: {stats.get('cpu_percent', 'N/A')}%")
                    print(f"  🧠 Memory: {stats.get('memory_available_gb', 'N/A'):.1f} GB available")
                    if stats.get('battery') and 'percent' in stats['battery']:
                        battery = stats['battery']
                        print(f"  🔋 Battery: {battery['percent']}% {'(Charging)' if battery['plugged'] else ''}")
                    
                    # Create voice-friendly stats message
                    voice_message = f"Current time is {stats.get('time', 'unknown')}. "
                    voice_message += f"Date: {stats.get('date', 'unknown')}. "
                    voice_message += f"CPU usage: {stats.get('cpu_percent', 0)}%. "
                    voice_message += f"Memory available: {stats.get('memory_available_gb', 0):.1f} gigabytes. "
                    if stats.get('battery') and 'percent' in stats['battery']:
                        battery = stats['battery']
                        voice_message += f"Battery: {battery['percent']}%"
                        if battery['plugged']:
                            voice_message += " and charging."
                
                if "results" in result:
                    # Web search results
                    search_results = result['results']
                    print(Fore.WHITE + f"\n{search_results}\n")
                    # Create shorter voice summary for search results
                    voice_message = f"Search results: {search_results[:300]}" if len(search_results) > 300 else search_results
                
                print(Fore.GREEN + f"\n✅ {message}\n")
                voice.respond(voice_message)  # Speak the actual data, not just "Done"
            else:
                error_msg = result.get("message", "Operation failed")
                print(Fore.RED + f"\n❌ {error_msg}\n")
                voice.respond(error_msg)
            
            # Memory monitoring
            if config.MONITOR_MEMORY:
                memory_mb = process.memory_info().rss / (1024 * 1024)
                if memory_mb > config.MEMORY_WARNING_THRESHOLD:
                    print(Fore.YELLOW + f"[!] Memory usage: {memory_mb:.0f} MB")
        
        except KeyboardInterrupt:
            print(Fore.YELLOW + "\n\n[!] Use 'exit' to quit properly")
        
        except Exception as e:
            print(Fore.RED + f"\n[X] Unexpected error: {str(e)}\n")
            if config.DEBUG_MODE:
                import traceback
                traceback.print_exc()


if __name__ == "__main__":
    main()
