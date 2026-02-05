# Positive Tarot App - Walkthrough

## Overview
This application is a "Positive Tarot" reading service. It guarantees a positive, forward-looking interpretation for every card drawn, adhering to the persona of an "Ultra Positive Fortune Teller".

## Features
- **Always Positive**: Even traditionally negative cards (Death, Tower) are interpreted as opportunities for rebirth and positive change.
- **Mystical Design**: Built with Tailwind CSS, featuring glassmorphism, floating particles, and smooth card flip animations.
- **Responsive**: Works on desktop and mobile.

## Prerequisites
- Python 3.x
- Flask (`pip install flask`)

## How to Run
1.  **Start the Server**:
    Open a terminal in the project directory and run:
    ```bash
    python app.py
    ```
2.  **Open the Application**:
    Open your web browser and navigate to:
    [http://127.0.0.1:5000](http://127.0.0.1:5000)

## How to Use
1.  Click the **"運命を占う"** (Draw Fate) button or the card itself.
2.  Watch the card flip animation.
3.  Read your positive fortune!

## File Structure
- `app.py`: The Flask backend containing the Tarot logic and positive card definitions.
- `templates/index.html`: The frontend with Tailwind CSS and JavaScript.
- `SKILL.md`: The definition of the "Positive Tarot Fortune Teller" persona.
