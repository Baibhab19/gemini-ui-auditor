import asyncio  # Handles running asynchronous functions (tasks that run concurrently)
import os  # Interacts with the operating system to check files and read variables
from dotenv import load_dotenv  # Loads secret configuration keys from a hidden '.env' file
from google import genai  # Imports the modern, official Google GenAI library
from google.genai import types  # Imports specific structure types required by the GenAI API
from playwright.async_api import async_playwright  # Imports Playwright's asynchronous browser automation engine
from rich.console import Console  # Handles beautifully formatted terminal output
from rich.markdown import Markdown  # Parses and renders markdown into clean text layouts

# Look for the .env file in your directory and load its key-value pairs into system memory
load_dotenv()

# Extract the value of the 'GEMINI_API_KEY' variable that was just loaded into memory
api_key = os.getenv("GEMINI_API_KEY")

# Safety check: If the API key is empty or missing, stop execution immediately with a clear error
if not api_key:
    raise ValueError("❌ Error: GEMINI_API_KEY is missing from your .env file!")

# Initialize the official Google GenAI client object using your validated API key
client = genai.Client(api_key=api_key)

# Define the asynchronous main engine of our scraper pipeline
async def main():
    # Context manager to cleanly start Playwright and ensure it shuts down safely even if errors occur
    async with async_playwright() as p:
        print("🤖 Launching Auditor Browser...")
        
        # Launch an actual instance of the Chromium browser (set headless=True to run it invisibly)
        browser = await p.chromium.launch(headless=False)
        
        # Check if the session file exists from a previous manual authentication step
        if os.path.exists("state.json"):
            print("🍪 Injecting active session state...")
            # Create a browsing context pre-loaded with your saved login cookies and storage tokens
            context = await browser.new_context(storage_state="state.json")
        else:
            print("🆕 Launching fresh browser context without cookies...")
            # Create a completely blank browsing context if no session file exists
            context = await browser.new_context()
            
        # Open a new tab (page) within our configured browser context
        page = await context.new_page()
        
        # Lock the screen size to a standard desktop layout to guarantee accurate UI design evaluation
        await page.set_viewport_size({"width": 1440, "height": 900})
        
        # Define the specific web address we want to audit
        url = "https://www.iiit-bh.ac.in/"
        print(f"🌐 Navigating to target site: {url}...")
        
        # Instruct the browser to load the website and wait until the basic page network returns
        await page.goto(url)
        
        # Pause execution for 4 seconds to let lazy-loaded layout images, webfonts, and animations settle down
        await asyncio.sleep(4)
        
        # Create an empty list container to collect all image parts prepared for Gemini
        gemini_images = []
        
        # A loop running exactly 3 times to capture three vertical screen snapshots down the page
        for i in range(3):
            # Generate a unique sequential file name for each individual UI fold captured
            screenshot_path = f"ui_fold_{i+1}.png"
            
            # Command Playwright to capture pixels of the current active browser viewport and save it
            await page.screenshot(path=screenshot_path)
            print(f"📸 Captured Fold {i+1}: {screenshot_path}")
            
            # Open the freshly generated image file in read-binary mode ('rb')
            with open(screenshot_path, "rb") as image_file:
                # Read the raw file bytes directly into memory
                image_bytes = image_file.read()
                
            # Wrap the raw binary image data into the exact visual part schema expected by Gemini
            image_part = types.Part.from_bytes(
                data=image_bytes,
                mime_type="image/png",
                )
            
            # Append this structured visual data component into our image list tracker
            gemini_images.append(image_part)
            
            # If we are on loop index 0 or 1, scroll the page down to reveal new content for the next shot
            if i < 2:
                # Run an internal browser JavaScript instruction to scroll downward by 800 pixels
                await page.evaluate("window.scrollBy(0, 800)")
                # Give the web elements 2 full seconds to fade in or render safely after scrolling before next loop shot
                await asyncio.sleep(2.0)
        
        # Define a heavily structured system prompt instructing Gemini exactly how to audit the interface
        ui_audit_prompt = (
            "You are a Senior UI/UX Engineer and Design Auditor. Analyze these consecutive "
            "screenshots of the webpage layout from top to bottom. Generate a professional UI Audit Report "
            "structured exactly with the following Markdown headers:\n\n"
            
            "## 🕵️‍♂️ Visual Identity & Layout Consistency\n"
            "- Evaluate the grid alignment, whitespace usage, and balancing of elements.\n"
            "- Note if components look cluttered, misplaced, or cut off.\n\n"
            
            "## 🎨 Typography & Hierarchy\n"
            "- Analyze contrast, text readability, font pairings, and size relationships.\n"
            "- Call out any specific text areas where readability is poor against the background.\n\n"
            
            "## ⚡ Information Architecture & UX Friction\n"
            "- Identify the clear 'Call to Action' (CTA) or focal point of each section.\n"
            "- Point out any visual distractions or confusing elements that cause user friction.\n\n"
            
            "## 🛠️ Actionable UI/UX Recommendations\n"
            "- Provide a clear, bulleted list of the top 3 concrete visual improvements to implement."
        )
        
        # Combine the string instructions and all 3 visual image parts into a single execution payload list
        payload = [ui_audit_prompt] + gemini_images
        
        print("\n🧠 Processing UI Analysis via Gemini 2.5 Flash...")
        
        # Execute the multimodal model call passing the unified instruction/image array context
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=payload
        )
        
        print("\n================ 📄 VISUAL UI AUDIT REPORT ================")
        
        # Initialize the Rich console engine to parse and render text beautifully
        console = Console()
        
        # Parse the raw markdown payload into a cleanly formatted, terminal-friendly text layout
        formatted_report = Markdown(response.text)
        
        # Print out the structured text report without raw markdown characters like ## or **
        console.print(formatted_report)
        
        print("===========================================================\n")
        
        # Safely shut down the browser session and clean up memory links
        await browser.close()

# Standard Python entry guard checking if this file is run directly via terminal
if __name__ == "__main__":
    # Start the event loop and pass it our main asynchronous function setup
    asyncio.run(main())
