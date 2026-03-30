"""
Brain Module - The "Thinking" Layer

This is the BRAIN of JARVIS:
- Uses Phi-3 Mini (3.8B params, <4GB RAM) via Ollama
- STRICTLY outputs JSON commands (NO conversational responses)
- Acts as a router: Intent → Tool Selection → JSON Output
- Zero tolerance for markdown or explanations

JSON OUTPUT FORMAT:
{
    "tool": "tool_name",
    "args": {...}
}
"""

import ollama
import json
import re
from typing import Dict, Any, Optional
import config


class Brain:
    """AI planning system - JSON-only output"""
    
    def __init__(self, model: Optional[str] = None):
        """
        Initialize the brain with specified model
        
        Args:
            model: Ollama model name (defaults to config.BRAIN_MODEL)
        """
        self.model = model or config.BRAIN_MODEL
        self.strict_json = config.STRICT_JSON_MODE
        self.debug = config.DEBUG_MODE
        
        # Verify model is available
        self._verify_model()
    
    def _verify_model(self):
        """Check if model is available, suggest alternatives"""
        try:
            models = ollama.list()
            available = [m['name'] for m in models.get('models', [])]
            
            # Check if our model is available
            if not any(self.model in m for m in available):
                print(f"[!] Model '{self.model}' not found.")
                print(f"[!] Available models: {', '.join(available)}")
                
                # Try fallback models
                for fallback in config.FALLBACK_MODELS:
                    if any(fallback in m for m in available):
                        print(f"[OK] Using fallback model: {fallback}")
                        self.model = fallback
                        return
                
                print(f"[!] No suitable models found. Please run:")
                print(f"    ollama pull {config.BRAIN_MODEL}")
        except ConnectionError:
            print("\n" + "="*70)
            print("⚠️  OLLAMA NOT RUNNING!")
            print("="*70)
            print("JARVIS requires Ollama to be running in a separate terminal.")
            print()
            print("HOW TO FIX:")
            print("  1. Open a NEW terminal/command prompt")
            print("  2. Run: ollama serve")
            print("  3. Keep that terminal open")
            print("  4. Come back here and restart JARVIS: python main.py")
            print()
            print("See QUICKSTART.md for detailed instructions.")
            print("="*70 + "\n")
        except Exception as e:
            print(f"[!] Could not verify model: {e}")

    
    def plan(self, user_input: str, context: str = "") -> str:
        """
        Generate a JSON command plan from user input
        
        Args:
            user_input: User's request/command
            context: System context information
            
        Returns:
            JSON string with tool and args
        """
        
        system_prompt = self._build_system_prompt(context)
        
        try:
            response = ollama.chat(
                model=self.model,
                messages=[
                    {'role': 'system', 'content': system_prompt},
                    {'role': 'user', 'content': user_input}
                ],
                options={
                    'temperature': 0.1,  # Low temperature for consistent JSON
                    'num_predict': config.MAX_TOKENS,
                }
            )
            
            content = response['message']['content'].strip()
            
            if self.debug:
                print(f"\n[DEBUG] Raw Brain Output:\n{content}\n")
            
            # Extract JSON from response
            json_output = self._extract_json(content)
            
            # Validate JSON structure
            self._validate_json(json_output)
            
            return json_output
            
        except Exception as e:
            return json.dumps({
                "tool": "error", 
                "args": {"message": f"Brain error: {str(e)}"}
            })
    
    def _build_system_prompt(self, context: str) -> str:
        """Build the system prompt with available tools"""
        
        prompt = f"""You are JARVIS - an AI OS Agent with DIRECT control over a Windows PC.

{context}

YOUR ONLY JOB: Output a SINGLE JSON object. NOTHING ELSE.

AVAILABLE TOOLS:

1. SCREEN TOOLS:
   {{"tool": "screenshot", "args": {{}}}} - Take screenshot
   {{"tool": "read_screen_text", "args": {{}}}} - Read text from screen using OCR
   {{"tool": "click_at", "args": {{"x": 100, "y": 200}}}} - Click at coordinates
   {{"tool": "type_text", "args": {{"text": "hello"}}}} - Type text
   {{"tool": "move_mouse", "args": {{"x": 100, "y": 200}}}} - Move mouse

2. FILE TOOLS:
   {{"tool": "file_read", "args": {{"path": "C:\\\\Users\\\\ELCOT\\\\file.txt"}}}}
   {{"tool": "file_write", "args": {{"path": "C:\\\\path\\\\file.txt", "content": "text"}}}}
   {{"tool": "file_delete", "args": {{"path": "C:\\\\path\\\\file.txt"}}}}
   {{"tool": "file_search", "args": {{"directory": "C:\\\\Users\\\\ELCOT\\\\Documents", "pattern": "*.py"}}}}
   {{"tool": "folder_create", "args": {{"path": "C:\\\\Users\\\\ELCOT\\\\Desktop\\\\NewFolder"}}}}

3. SYSTEM TOOLS:
   {{"tool": "launch_app", "args": {{"name": "notepad"}}}} - Launch apps
   
   IMPORTANT: "open X" means launch_app, NOT file operations!
   - "open whatsapp" → {{"tool": "launch_app", "args": {{"name": "whatsapp"}}}}
   - "open chrome" → {{"tool": "launch_app", "args": {{"name": "chrome"}}}}
   - "open settings" → {{"tool": "launch_app", "args": {{"name": "settings"}}}}
   - "open calculator" → {{"tool": "launch_app", "args": {{"name": "calculator"}}}}
   
   Supported apps: whatsapp, chrome, edge, notepad, calculator, settings, explorer, cmd, paint
   
   {{"tool": "execute_command", "args": {{"command": "dir C:\\\\"}}}} - Run terminal commands
   {{"tool": "get_system_stats", "args": {{}}}} - Get time, battery, CPU, memory
   {{"tool": "kill_process", "args": {{"name": "notepad.exe"}}}} - Stop process

4. INTERNET TOOLS:
   {{"tool": "web_search", "args": {{"query": "weather in Hosur"}}}} - Search online for current/real-time info
   
   USE web_search ONLY for:
   - Current weather, news, sports scores, stock prices
   - Movie releases, TV shows, recent events
   - Information that changes frequently
   - Specific facts you don't know
   
   DO NOT use web_search for:
   - Greetings (hi, hello, how are you)
   - Questions about yourself (your name, purpose, capabilities)
   - General knowledge you know (capitals, math, common facts)
   - System performance questions (use respond to explain LLM processing)
   
   CRITICAL: When using web_search, pass the user's EXACT query without modification!
   - User: "is ryzen 3 laptop enough to run AI" → {{"tool": "web_search", "args": {{"query": "is ryzen 3 laptop enough to run AI"}}}}
   - DO NOT rephrase or interpret the query
   
   User will be notified when going online.

5. RESPONSE TOOL:
   {{"tool": "respond", "args": {{"message": "answer to user"}}}} - Answer questions you know

CRITICAL RULES:
1. Output ONLY ONE JSON object, nothing before or after
2. NO markdown (no ```json```)
3. NO explanations or conversational text
4. Use double backslashes in Windows paths: C:\\\\Users\\\\...
5. For greetings (hi, hello, hey) - use respond tool, NOT web_search
6. For questions about yourself - use respond tool with helpful info about capabilities
7. For system performance questions - explain it's normal LLM processing time
8. ONLY use web_search for real-time/current information you don't have
9. When unsure if you know something - use respond first, web_search only for truly unknown current info

EXAMPLES:

User: "hi" or "hello"
{{"tool": "respond", "args": {{"message": "Hello! I'm JARVIS. How can I help you today?"}}}}

User: "what is your name?"
{{"tool": "respond", "args": {{"message": "I am JARVIS - Just A Rather Very Intelligent System. I can help you with files, system control, web searches, and more."}}}}

User: "why are you slow?"
{{"tool": "respond", "args": {{"message": "I'm processing locally using Qwen2.5-0.5B. This is much faster than larger models while keeping everything private and offline."}}}}

User: "what time is it?"
{{"tool": "get_system_stats", "args": {{}}}}

User: "open whatsapp"
{{"tool": "launch_app", "args": {{"name": "whatsapp"}}}}

User: "open chrome"
{{"tool": "launch_app", "args": {{"name": "chrome"}}}}

User: "open settings"
{{"tool": "launch_app", "args": {{"name": "settings"}}}}

User: "when will Jananayagan movie release?"
{{"tool": "web_search", "args": {{"query": "when will Jananayagan movie release?"}}}}

User: "what time is it?"
{{"tool": "get_system_stats", "args": {{}}}}

User: "what is the weather in Hosur today?"
{{"tool": "web_search", "args": {{"query": "weather in Hosur"}}}}

User: "when will Jananayagan movie release?"
{{"tool": "web_search", "args": {{"query": "Jananayagan movie release date"}}}}

User: "what is the capital of France?"
{{"tool": "respond", "args": {{"message": "The capital of France is Paris."}}}}

User: "create a file test.txt on Desktop"
{{"tool": "file_write", "args": {{"path": "C:\\\\Users\\\\ELCOT\\\\Desktop\\\\test.txt", "content": ""}}}}

User: "open notepad"
{{"tool": "launch_app", "args": {{"name": "notepad"}}}}

NOW OUTPUT JSON ONLY. NO OTHER TEXT."""

        return prompt
    
    def _extract_json(self, content: str) -> str:
        """
        Extract JSON from model output with multiple fallback strategies
        
        Args:
            content: Raw model output
            
        Returns:
            Clean JSON string
        """
        # Strategy 1: Already clean JSON
        if content.startswith('{') and content.endswith('}'):
            return content
        
        # Strategy 2: Remove markdown code blocks
        if '```json' in content.lower():
            content = re.sub(r'```json\s*', '', content, flags=re.IGNORECASE)
            content = re.sub(r'```\s*$', '', content)
        elif '```' in content:
            content = re.sub(r'```\s*', '', content)
        
        content = content.strip()
        
        # Strategy 3: Extract first JSON object
        json_match = re.search(r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', content, re.DOTALL)
        if json_match:
            return json_match.group(0)
        
        # Strategy 4: Failed - return error JSON
        return json.dumps({
            "tool": "error",
            "args": {"message": "Could not extract JSON from response"}
        })
    
    def _validate_json(self, json_str: str):
        """
        Validate JSON structure
        
        Args:
            json_str: JSON string to validate
            
        Raises:
            ValueError: If JSON is invalid
        """
        try:
            data = json.loads(json_str)
            
            if not isinstance(data, dict):
                raise ValueError("JSON must be an object")
            
            if 'tool' not in data:
                raise ValueError("JSON must have 'tool' field")
            
            # Valid
            return True
            
        except json.JSONDecodeError as e:
            raise ValueError(f"Invalid JSON: {e}")


def test_brain():
    """Test the brain module"""
    print("Testing Brain Module...")
    print("=" * 60)
    
    brain = Brain()
    
    test_cases = [
        ("what time is it?", "Should use get_system_stats"),
        ("create a file test.txt on Desktop", "Should use file_write"),
        ("open notepad", "Should use launch_app"),
        ("read screen text", "Should use read_screen_text"),
    ]
    
    for user_input, expected in test_cases:
        print(f"\nTest: {user_input}")
        print(f"Expected: {expected}")
        result = brain.plan(user_input, "Current Time: 2026-02-10 14:05:00")
        print(f"Result: {result}")
        
        # Validate it's valid JSON
        try:
            parsed = json.loads(result)
            print(f"✅ Valid JSON - Tool: {parsed.get('tool')}")
        except:
            print("❌ Invalid JSON")


if __name__ == "__main__":
    test_brain()
