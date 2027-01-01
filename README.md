# SkillMe-Passguard
Scanning or attacking systems you do not own or have written permission to test is illegal, and this project only runs on your own machine.

## What it does
PassGuard checks a password's length and character types, rates it as weak, medium or strong, and gives tips to make it stronger.

## How to run it
1. Install Python.
2. In the project folder, run: `python passguard.py`
3. Type a sample password (it stays hidden).

## Limitations
This tool can rate `Password1!` as strong, even though it is easy to guess, because it does not check for common words, predictable patterns or leaked passwords.
