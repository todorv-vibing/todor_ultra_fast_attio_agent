# Todor Ultra Fast Attio Agent

Automated tool to add companies to Attio pipeline using browser-use and Chrome extension.

## Overview

This tool uses browser-use to control an authenticated Chrome browser instance, navigate to company websites, and automatically add them to the "Unicorn pipeline" in Attio using the Chrome extension.

## Prerequisites

- Python 3.8+
- Chrome browser with Attio extension installed
- Logged into Attio in your Chrome profile
- Chrome profile path configured

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python add_to_attio.py --url https://example.com
```

## How It Works

1. Launches Chrome with your authenticated profile
2. Navigates to the company website
3. Opens the Attio extension sidebar
4. Adds the company to "Unicorn pipeline"
5. Sets Owner to "Todor Valev"
6. Sets Source to "LinkedIn Sales Navigator"
