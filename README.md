# Policy Document Q&A Assistant (LLM-Based)

## Overview
This project is an LLM-powered assistant that helps users understand insurance policy documents by answering questions in simple language.

## Problem Statement
Insurance policies are lengthy and difficult for users to understand. This system allows users to ask natural language questions and receive accurate answers based strictly on policy content.

## LLM Used
- OpenAI GPT (via OpenAI API)

> LLM usage is mandatory as per task instructions.

## Features
- Upload PDF or text-based insurance policies
- Ask questions in natural language
- Accurate answers without hallucination
- Simple and clean UI

## Prompt Strategy
- Answers strictly from policy content
- No guessing or hallucination
- Clear message if information is missing

## How to Run
1. Clone the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
