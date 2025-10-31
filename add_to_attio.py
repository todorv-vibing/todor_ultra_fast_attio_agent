"""
Automated tool to add companies to Attio pipeline using browser-use.
"""
import asyncio
import os
import sys
import argparse
from pathlib import Path
from dotenv import load_dotenv

from langchain_anthropic import ChatAnthropic
from browser_use import Agent, Browser, BrowserConfig

# Load environment variables
load_dotenv()

# Configuration
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
CHROME_PROFILE_PATH = os.getenv("CHROME_PROFILE_PATH", "C:/Users/todor/AppData/Local/Google/Chrome/User Data")
CHROME_PROFILE_NAME = os.getenv("CHROME_PROFILE_NAME", "Default")

# Attio pipeline configuration
PIPELINE_NAME = "Unicorn pipeline"
OWNER_NAME = "Todor Valev"
OWNER_EMAIL = "todorv@launchub.com"
SOURCE_NAME = "LinkedIn Sales Navigator"


async def add_company_to_attio(company_url: str):
    """
    Add a company to Attio pipeline using browser automation.

    Args:
        company_url: The website URL of the company to add
    """

    # Detailed task instructions for the agent
    task = f"""
    You are helping to add a company to the Attio CRM pipeline. Follow these steps carefully:

    1. Navigate to the company website: {company_url}

    2. Wait for the page to fully load (give it a few seconds).

    3. Look for the Attio extension in the browser. The Attio sidebar should be visible on the right side of the page.
       - If you don't see the Attio sidebar, try clicking on the Attio extension icon in the browser toolbar.
       - The extension icon is usually in the top-right corner of the browser.

    4. Once the Attio sidebar is visible, click on the "Add to list" button in the sidebar.

    5. A dialog should appear to select a list. Choose "{PIPELINE_NAME}" from the list.
       - If there's a "Select list" button, click it to confirm.

    6. Set the Owner field:
       - Look for a field labeled "Owner" or "Find someone..."
       - Click into this field
       - Type or select "{OWNER_NAME}"
       - If "{OWNER_NAME}" is not found, try selecting "{OWNER_EMAIL}" instead

    7. Set the Source field:
       - Look for a field labeled "Source" or "Set Source..."
       - Click on it
       - Select "{SOURCE_NAME}" from the dropdown

    8. Submit the form:
       - Find and click the "Add to list" button to create the record
       - Wait for confirmation that the company was added successfully

    9. Report back whether the operation was successful or if there were any errors.

    Important notes:
    - Take your time with each step
    - If you encounter any popups or dialogs, handle them appropriately
    - If the Attio extension is not visible, it might not be installed or the page might not be supported
    - Look carefully for the exact button and field names mentioned above
    """

    # Initialize the browser with Chrome profile
    browser_config = BrowserConfig(
        chrome_instance_path=CHROME_PROFILE_PATH,
        chrome_user_data_dir=CHROME_PROFILE_PATH,
        chrome_profile_name=CHROME_PROFILE_NAME,
        headless=False,  # We need to see the browser to interact with the extension
        disable_security=False,  # Keep security enabled since we're using authenticated profile
    )

    browser = Browser(config=browser_config)

    # Initialize the LLM
    llm = ChatAnthropic(
        model="claude-3-5-sonnet-20241022",
        api_key=ANTHROPIC_API_KEY,
        temperature=0,
    )

    # Create the agent
    agent = Agent(
        task=task,
        llm=llm,
        browser=browser,
    )

    print(f"\n🚀 Starting automation for: {company_url}")
    print(f"📋 Pipeline: {PIPELINE_NAME}")
    print(f"👤 Owner: {OWNER_NAME}")
    print(f"📍 Source: {SOURCE_NAME}\n")

    try:
        # Run the agent
        result = await agent.run()
        print("\n✅ Automation completed!")
        print(f"Result: {result}")
        return result

    except Exception as e:
        print(f"\n❌ Error during automation: {str(e)}")
        raise

    finally:
        # Close the browser
        await browser.close()


def main():
    """Main entry point for the script."""
    parser = argparse.ArgumentParser(
        description="Add a company to Attio pipeline using browser automation"
    )
    parser.add_argument(
        "--url",
        type=str,
        required=True,
        help="The website URL of the company to add (e.g., https://example.com)"
    )

    args = parser.parse_args()

    # Validate API key
    if not ANTHROPIC_API_KEY:
        print("❌ Error: ANTHROPIC_API_KEY not found in environment variables")
        print("Please create a .env file with your API key (see .env.example)")
        sys.exit(1)

    # Validate Chrome profile path
    chrome_profile = Path(CHROME_PROFILE_PATH)
    if not chrome_profile.exists():
        print(f"❌ Error: Chrome profile path not found: {CHROME_PROFILE_PATH}")
        print("Please update CHROME_PROFILE_PATH in your .env file")
        sys.exit(1)

    # Run the automation
    asyncio.run(add_company_to_attio(args.url))


if __name__ == "__main__":
    main()
