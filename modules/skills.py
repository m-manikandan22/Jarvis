"""
Skills Module - The "Hands" of JARVIS

This is the BODY that executes commands from the BRAIN.
All the heavy lifting happens here to keep the LLM lightweight.

Categories:
1. Screen Control: Screenshot, OCR, mouse/keyboard automation
2. File System: Read, write, delete, search, organize
3. System Control: Launch apps, execute commands, get stats
"""

import os
import subprocess
import pyautogui
import datetime
import time
import psutil
from pathlib import Path
from typing import Dict, Any, Optional
import config

# Configure PyAutoGUI safety
pyautogui.FAILSAFE = config.PYAUTOGUI_FAILSAFE


# =============================================
# SCREEN CONTROL TOOLS
# =============================================

def screenshot() -> Dict[str, Any]:
    """
    Take a screenshot
    
    Returns:
        {"success": bool, "path": str, "message": str}
    """
    try:
        pyautogui.screenshot(config.SCREENSHOT_PATH)
        return {
            "success": True,
            "path": config.SCREENSHOT_PATH,
            "message": f"Screenshot saved to {config.SCREENSHOT_PATH}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Screenshot failed: {str(e)}"
        }


def read_screen_text() -> Dict[str, Any]:
    """
    Read text from screen using Tesseract OCR
    
    Returns:
        {"success": bool, "text": str, "message": str}
    """
    try:
        import pytesseract
        from PIL import Image
        
        # Set Tesseract path
        tesseract_path = config.get_tesseract_path()
        if not tesseract_path:
            return {
                "success": False,
                "message": "Tesseract OCR not found. Please install from: https://github.com/UB-Mannheim/tesseract/wiki"
            }
        
        pytesseract.pytesseract.tesseract_cmd = tesseract_path
        
        # Take screenshot
        screenshot_result = screenshot()
        if not screenshot_result["success"]:
            return screenshot_result
        
        # Read text from screenshot
        image = Image.open(config.SCREENSHOT_PATH)
        text = pytesseract.image_to_string(image)
        
        return {
            "success": True,
            "text": text,
            "message": f"Extracted {len(text)} characters from screen"
        }
        
    except ImportError:
        return {
            "success": False,
            "message": "pytesseract not installed. Run: pip install pytesseract"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"OCR failed: {str(e)}"
        }


def click_at(x: int, y: int) -> Dict[str, Any]:
    """
    Click at specific screen coordinates
    
    Args:
        x: X coordinate
        y: Y coordinate
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        pyautogui.click(x, y)
        return {
            "success": True,
            "message": f"Clicked at ({x}, {y})"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Click failed: {str(e)}"
        }


def type_text(text: str) -> Dict[str, Any]:
    """
    Type text using keyboard automation
    
    Args:
        text: Text to type
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        pyautogui.write(text, interval=config.TYPING_INTERVAL)
        return {
            "success": True,
            "message": f"Typed: {text[:50]}{'...' if len(text) > 50 else ''}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Typing failed: {str(e)}"
        }


def move_mouse(x: int, y: int) -> Dict[str, Any]:
    """
    Move mouse to specific coordinates
    
    Args:
        x: X coordinate
        y: Y coordinate
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        pyautogui.moveTo(x, y)
        return {
            "success": True,
            "message": f"Moved mouse to ({x}, {y})"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Mouse movement failed: {str(e)}"
        }


# =============================================
# FILE SYSTEM TOOLS
# =============================================

def file_read(path: str) -> Dict[str, Any]:
    """
    Read a file from anywhere on the system
    
    Args:
        path: Full file path
        
    Returns:
        {"success": bool, "content": str, "message": str}
    """
    try:
        # Check file size
        file_size_mb = os.path.getsize(path) / (1024 * 1024)
        if file_size_mb > config.MAX_FILE_SIZE_MB:
            return {
                "success": False,
                "message": f"File too large ({file_size_mb:.1f}MB). Max: {config.MAX_FILE_SIZE_MB}MB"
            }
        
        with open(path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        return {
            "success": True,
            "content": content,
            "message": f"Read {len(content)} characters from {path}"
        }
        
    except UnicodeDecodeError:
        # Try binary mode for non-text files
        try:
            with open(path, 'rb') as f:
                content = f.read()
            return {
                "success": True,
                "content": f"[Binary file, {len(content)} bytes]",
                "message": "Binary file detected"
            }
        except Exception as e:
            return {
                "success": False,
                "message": f"Failed to read binary file: {str(e)}"
            }
    except FileNotFoundError:
        return {
            "success": False,
            "message": f"File not found: {path}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Read failed: {str(e)}"
        }


def file_write(path: str, content: str) -> Dict[str, Any]:
    """
    Create or write to a file anywhere on the system
    
    Args:
        path: Full file path
        content: Content to write
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        # Create parent directory if it doesn't exist
        os.makedirs(os.path.dirname(path), exist_ok=True)
        
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return {
            "success": True,
            "message": f"File created: {path} ({len(content)} chars)"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Write failed: {str(e)}"
        }


def file_delete(path: str) -> Dict[str, Any]:
    """
    Delete a file (requires confirmation in main loop)
    
    Args:
        path: Full file path
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        if not os.path.exists(path):
            return {
                "success": False,
                "message": f"File not found: {path}"
            }
        
        os.remove(path)
        return {
            "success": True,
            "message": f"File deleted: {path}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Delete failed: {str(e)}"
        }


def file_search(directory: str, pattern: str) -> Dict[str, Any]:
    """
    Search for files matching a pattern
    
    Args:
        directory: Directory to search in
        pattern: File pattern (e.g., *.py, test*.txt)
        
    Returns:
        {"success": bool, "files": list, "message": str}
    """
    try:
        from pathlib import Path
        
        if not os.path.exists(directory):
            return {
                "success": False,
                "message": f"Directory not found: {directory}"
            }
        
        # Search for files
        path = Path(directory)
        files = list(path.rglob(pattern))
        
        # Limit results to prevent overwhelming output
        max_results = 50
        file_paths = [str(f) for f in files[:max_results]]
        
        return {
            "success": True,
            "files": file_paths,
            "count": len(files),
            "message": f"Found {len(files)} files matching '{pattern}'" + 
                      (f" (showing first {max_results})" if len(files) > max_results else "")
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Search failed: {str(e)}"
        }


def folder_create(path: str) -> Dict[str, Any]:
    """
    Create a new folder
    
    Args:
        path: Full folder path
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        os.makedirs(path, exist_ok=True)
        return {
            "success": True,
            "message": f"Folder created: {path}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Folder creation failed: {str(e)}"
        }


# =============================================
# SYSTEM CONTROL TOOLS
# =============================================

def launch_app(name: str) -> Dict[str, Any]:
    """
    Launch an application using Windows start command
    
    Args:
        name: Application name (whatsapp, chrome, notepad, settings, etc.)
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        import subprocess
        app_name = name.lower().strip()
        
        # Common app mappings for better compatibility
        app_mappings = {
            'whatsapp': 'whatsapp:',  # WhatsApp protocol
            'settings': 'ms-settings:',  # Windows Settings
            'notepad': 'notepad',
            'chrome': 'chrome',
            'edge': 'msedge',
            'microsoft edge': 'msedge',
            'calculator': 'calc',
            'calc': 'calc',
            'explorer': 'explorer',
            'file explorer': 'explorer',
            'cmd': 'cmd',
            'command prompt': 'cmd',
            'powershell': 'powershell',
            'paint': 'mspaint',
            'wordpad': 'write',
            'task manager': 'taskmgr',
            'taskmgr': 'taskmgr',
            'control panel': 'control',
            'firefox': 'firefox',
            'brave': 'brave',
        }
        
        # Get the command to run
        command = app_mappings.get(app_name, app_name)
        
        # List of known Windows/common apps - don't check PATH for these
        known_apps = ['notepad', 'calc', 'mspaint', 'write', 'explorer', 
                     'cmd', 'powershell', 'taskmgr', 'control', 'msedge',
                     'chrome', 'firefox', 'brave']
        
        # For protocol-based apps (whatsapp:, ms-settings:), just try to launch
        if ':' in command:
            subprocess.Popen(f'start {command}', shell=True, 
                            stdout=subprocess.DEVNULL, 
                            stderr=subprocess.DEVNULL)
            return {
                "success": True,
                "message": f"Launched: {name}"
            }
        
        # For known apps, just try to launch without checking
        if command in known_apps:
            subprocess.Popen(f'start {command}', shell=True, 
                            stdout=subprocess.DEVNULL, 
                            stderr=subprocess.DEVNULL)
            return {
                "success": True,
                "message": f"Launched: {name}"
            }
        
        # For unknown apps, check if they exist first
        try:
            check_result = subprocess.run(f'where {command}', 
                                         shell=True, 
                                         capture_output=True, 
                                         text=True,
                                         timeout=2)
            
            if check_result.returncode != 0:
                # Try launching anyway (might be a Store app or in Start Menu)
                subprocess.Popen(f'start {command}', shell=True, 
                                stdout=subprocess.DEVNULL, 
                                stderr=subprocess.DEVNULL)
                return {
                    "success": True,
                    "message": f"Attempted to launch: {name}"
                }
        except subprocess.TimeoutExpired:
            pass
        
        # Try to launch the app
        subprocess.Popen(f'start {command}', shell=True, 
                        stdout=subprocess.DEVNULL, 
                        stderr=subprocess.DEVNULL)
        
        return {
            "success": True,
            "message": f"Launched: {name}"
        }
            
    except Exception as e:
        return {
            "success": False,
            "message": f"Launch failed: {str(e)}"
        }


def execute_command(command: str) -> Dict[str, Any]:
    """
    Execute a terminal command (requires confirmation in main loop)
    
    Args:
        command: Command to execute
        
    Returns:
        {"success": bool, "output": str, "message": str}
    """
    try:
        # Check for blocked commands
        command_lower = command.lower()
        for blocked in config.BLOCKED_COMMANDS:
            if blocked in command_lower:
                return {
                    "success": False,
                    "message": f"BLOCKED: Command contains dangerous pattern: {blocked}"
                }
        
        # Execute command
        result = subprocess.check_output(
            command,
            shell=True,
            stderr=subprocess.STDOUT,
            text=True,
            timeout=30
        )
        
        return {
            "success": True,
            "output": result,
            "message": "Command executed successfully"
        }
        
    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "message": "Command timed out (30s limit)"
        }
    except subprocess.CalledProcessError as e:
        return {
            "success": False,
            "output": e.output,
            "message": f"Command failed with error code {e.returncode}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Execution failed: {str(e)}"
        }


def get_system_stats() -> Dict[str, Any]:
    """
    Get current system statistics
    
    Returns:
        {"success": bool, "stats": dict, "message": str}
    """
    try:
        # Get screen size
        screen_width, screen_height = pyautogui.size()
        
        # Get battery info
        try:
            battery = psutil.sensors_battery()
            battery_info = {
                "percent": battery.percent,
                "plugged": battery.power_plugged,
                "time_left": battery.secsleft if battery.secsleft != psutil.POWER_TIME_UNLIMITED else "Unlimited"
            } if battery else {"status": "Not available"}
        except:
            battery_info = {"status": "Not available"}
        
        # Get memory info
        memory = psutil.virtual_memory()
        
        stats = {
            "time": datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            "date": datetime.datetime.now().strftime('%A, %B %d, %Y'),
            "screen_resolution": f"{screen_width}x{screen_height}",
            "cpu_percent": psutil.cpu_percent(interval=0.1),
            "memory_percent": memory.percent,
            "memory_available_gb": memory.available / (1024**3),
            "battery": battery_info,
            "user_profile": config.USER_PROFILE,
            "current_directory": os.getcwd()
        }
        
        return {
            "success": True,
            "stats": stats,
            "message": "System stats retrieved"
        }
        
    except Exception as e:
        return {
            "success": False,
            "message": f"Stats retrieval failed: {str(e)}"
        }


def kill_process(name: str) -> Dict[str, Any]:
    """
    Kill a process by name (requires confirmation in main loop)
    
    Args:
        name: Process name (e.g., notepad.exe)
        
    Returns:
        {"success": bool, "message": str}
    """
    try:
        killed = False
        for proc in psutil.process_iter(['name']):
            if proc.info['name'].lower() == name.lower():
                proc.kill()
                killed = True
        
        if killed:
            return {
                "success": True,
                "message": f"Killed process: {name}"
            }
        else:
            return {
                "success": False,
                "message": f"Process not found: {name}"
            }
            
    except Exception as e:
        return {
            "success": False,
            "message": f"Kill failed: {str(e)}"
        }




# =============================================
# INTERNET/WEB TOOLS
# =============================================

def web_search(query: str) -> Dict[str, Any]:
    """
    Search the internet with smart hierarchy:
    1. DuckDuckGo (free) - for generic queries
    2. Google Custom Search API - for recent/time-sensitive or when DDG fails
    
    Args:
        query: Search query
        
    Returns:
        {"success": bool, "results": str, "message": str}
    """
    try:
        import requests
        from urllib.parse import quote_plus
        import re
        
        # Notify user we're going online
        print("🌐 [INFO] Going online to search for: " + query)
        
        # Detect if query is time-sensitive (requires Google API)
        time_sensitive_keywords = [
            'latest', 'today', 'now', 'recent', 'current', 
            'this week', 'this month', '2025', '2026',
            'news', 'breaking', 'just', 'yesterday'
        ]
        is_time_sensitive = any(keyword in query.lower() for keyword in time_sensitive_keywords)
        
        # ============================================================
        # SPECIAL CASE: Weather (always use wttr.in - most reliable)
        # ============================================================
        if 'weather' in query.lower() or 'temperature' in query.lower() or 'forecast' in query.lower():
            try:
                location = re.sub(r'\b(weather|temperature|forecast|in|today|tomorrow|what|is|the)\b', 
                                '', query, flags=re.IGNORECASE).strip()
                if location:
                    weather_url = f"https://wttr.in/{quote_plus(location)}?format=j1"
                    weather_response = requests.get(weather_url, timeout=5)
                    if weather_response.status_code == 200:
                        data = weather_response.json()
                        current = data['current_condition'][0]
                        location_name = data['nearest_area'][0]['areaName'][0]['value']
                        
                        weather_info = f"""**Weather for {location_name}**:
🌡️ Temperature: {current['temp_C']}°C (feels like {current['FeelsLikeC']}°C)
🌤️ Condition: {current['weatherDesc'][0]['value']}
💧 Humidity: {current['humidity']}%
💨 Wind: {current['windspeedKmph']} km/h {current['winddir16Point']}
👁️ Visibility: {current['visibility']} km"""
                        
                        return {
                            "success": True,
                            "results": weather_info,
                            "message": f"Found weather for: {location_name}"
                        }
            except Exception as e:
                pass  # Fall through to other sources
        
        # ============================================================
        # STEP 1: Try DuckDuckGo first (if NOT time-sensitive)
        # ============================================================
        ddg_results = []
        
        if not is_time_sensitive:
            try:
                encoded_query = quote_plus(query)
                url = f"https://api.duckduckgo.com/?q={encoded_query}&format=json&no_html=1&skip_disambig=1"
                
                response = requests.get(url, timeout=10)
                response.raise_for_status()
                data = response.json()
                
                # Extract information
                if data.get('AbstractText'):
                    ddg_results.append(f"**Answer**: {data['AbstractText']}")
                    if data.get('AbstractURL'):
                        ddg_results.append(f"Source: {data['AbstractURL']}")
                
                # Related topics
                if data.get('RelatedTopics'):
                    topic_texts = []
                    for i, topic in enumerate(data['RelatedTopics'][:3], 1):
                        if isinstance(topic, dict) and topic.get('Text'):
                            topic_texts.append(f"{i}. {topic['Text']}")
                    if topic_texts:
                        ddg_results.append("\n**Related Information**:\n" + "\n".join(topic_texts))
                
                # If we got good results from DuckDuckGo, return them
                if ddg_results:
                    return {
                        "success": True,
                        "results": "\n\n".join(ddg_results) + "\n\n_Source: DuckDuckGo_",
                        "message": f"Found information about: {query}"
                    }
            except Exception as e:
                if config.DEBUG_MODE:
                    print(f"[DEBUG] DuckDuckGo failed: {e}")
                pass
        
        # ============================================================
        # STEP 2: Use Google Custom Search API (if configured and needed)
        # ============================================================
        if config.USE_GOOGLE_SEARCH:
            try:
                url = "https://www.googleapis.com/customsearch/v1"
                params = {
                    'key': config.GOOGLE_API_KEY,
                    'cx': config.GOOGLE_CSE_ID,
                    'q': query,
                    'num': 3  # Top 3 results
                }
                
                response = requests.get(url, params=params, timeout=10)
                response.raise_for_status()
                data = response.json()
                
                if 'items' in data:
                    results = ["**Search Results** (via Google):\n"]
                    for i, item in enumerate(data['items'][:3], 1):
                        title = item.get('title', 'No title')
                        snippet = item.get('snippet', '')
                        link = item.get('link', '')
                        results.append(f"{i}. **{title}**\n   {snippet}\n   Source: {link}")
                    
                    return {
                        "success": True,
                        "results": "\n\n".join(results),
                        "message": f"Found current information about: {query}"
                    }
            except requests.HTTPError as e:
                if e.response.status_code == 401:
                    print("[!] Google API key invalid. Check config.py")
                elif e.response.status_code == 403:
                    print("[!] Google API quota exceeded (100/day limit)")
                if config.DEBUG_MODE:
                    print(f"[DEBUG] Google Search failed: {e}")
                pass
            except Exception as e:
                if config.DEBUG_MODE:
                    print(f"[DEBUG] Google Search error: {e}")
                pass
        
        # ============================================================
        # No results from any source
        # ============================================================
        help_message = f"""I searched online for "{query}" but couldn't find detailed information.

**💡 To get better search results:**

1. **Add Google API Key** (100 free searches/day):
   - Get API key: https://console.cloud.google.com/
   - Enable "Custom Search API"
   - Set environment variable: GOOGLE_API_KEY=your_key
   - Or edit config.py directly

2. **Try different phrasing**:
   - "{query} Tamil movie"
   - "{query} 2026 release"
   - More specific keywords

3. **Use browser**: Say "open chrome" and search manually

Current: DuckDuckGo only (free but limited for recent info)
With Google API: Much better for time-sensitive queries!"""

        return {
            "success": True,
            "results": help_message,
            "message": "Search completed but limited results"
        }
            
    except requests.RequestException as e:
        return {
            "success": False,
            "message": f"Internet connection error: {str(e)}. Make sure you're connected to the internet."
        }
    except ImportError:
        return {
            "success": False,
            "message": "requests library not installed. Run: pip install requests"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Web search failed: {str(e)}"
        }


# =============================================
# SYSTEM TOOLS
# =============================================

def respond(message: str) -> Dict[str, Any]:
    """
    Simple response tool for answering questions
    
    Args:
        message: Message to display to user
        
    Returns:
        {"success": bool, "message": str}
    """
    return {
        "success": True,
        "message": message
    }



# =============================================
# TOOL ROUTING
# =============================================

# Map tool names to functions
TOOL_FUNCTIONS = {
    # Screen tools
    "screenshot": screenshot,
    "read_screen_text": read_screen_text,
    "click_at": click_at,
    "type_text": type_text,
    "move_mouse": move_mouse,
    
    # File tools
    "file_read": file_read,
    "file_write": file_write,
    "file_delete": file_delete,
    "file_search": file_search,
    "folder_create": folder_create,
    
    # System tools
    "launch_app": launch_app,
    "execute_command": execute_command,
    "get_system_stats": get_system_stats,
    "kill_process": kill_process,
    
    # Internet tools
    "web_search": web_search,
    
    # Response
    "respond": respond,
}


def execute_tool(tool_name: str, args: Dict[str, Any]) -> Dict[str, Any]:
    """
    Execute a tool by name with arguments
    
    Args:
        tool_name: Name of tool to execute
        args: Tool arguments
        
    Returns:
        Tool execution result
    """
    if tool_name not in TOOL_FUNCTIONS:
        return {
            "success": False,
            "message": f"Unknown tool: {tool_name}"
        }
    
    try:
        func = TOOL_FUNCTIONS[tool_name]
        result = func(**args) if args else func()
        return result
    except TypeError as e:
        return {
            "success": False,
            "message": f"Invalid arguments for {tool_name}: {str(e)}"
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Tool execution failed: {str(e)}"
        }


def requires_confirmation(tool_name: str, args: Dict[str, Any]) -> bool:
    """
    Check if a tool requires user confirmation before execution
    
    Args:
        tool_name: Name of tool
        args: Tool arguments
        
    Returns:
        True if confirmation required
    """
    if not config.REQUIRE_CONFIRMATION:
        return False
    
    # Always require confirmation for these tools
    dangerous_tools = ["file_delete", "execute_command", "kill_process"]
    
    if tool_name in dangerous_tools:
        return True
    
    # Check for dangerous operations in command
    if tool_name == "execute_command":
        command = args.get("command", "").lower()
        for danger in config.DANGEROUS_OPERATIONS:
            if danger in command:
                return True
    
    return False


if __name__ == "__main__":
    # Test skills
    print("Testing Skills Module...")
    print("=" * 60)
    
    # Test system stats
    result = get_system_stats()
    if result["success"]:
        print("✅ System Stats:")
        for key, value in result["stats"].items():
            print(f"   {key}: {value}")
    
    print()
    
    # Test folder create
    test_folder = os.path.join(config.DESKTOP, "JARVIS_TEST")
    result = folder_create(test_folder)
    print(f"{'✅' if result['success'] else '❌'} Folder Create: {result['message']}")
    
    # Clean up
    if os.path.exists(test_folder):
        os.rmdir(test_folder)
