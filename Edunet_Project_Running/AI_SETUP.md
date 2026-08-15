# AI Setup Guide

This guide will help you set up AI-powered roadmap generation using OpenAI's API.

## Quick Setup

1. **Get OpenAI API Key**
   - Visit https://platform.openai.com/api-keys
   - Sign up or log in to your OpenAI account
   - Create a new API key
   - Copy the key (you won't be able to see it again!)

2. **Set the API Key**

   **Option A: Environment Variable (Recommended)**
   
   Windows (PowerShell):
   ```powershell
   $env:OPENAI_API_KEY="your_api_key_here"
   ```
   
   Windows (Command Prompt):
   ```cmd
   set OPENAI_API_KEY=your_api_key_here
   ```
   
   macOS/Linux:
   ```bash
   export OPENAI_API_KEY="your_api_key_here"
   ```

   **Option B: Create .env file**
   - Create a `.env` file in the project root
   - Add: `OPENAI_API_KEY=your_api_key_here`
   - Note: Make sure `.env` is in `.gitignore` (it already is)

3. **Choose Model (Optional)**
   - Default: `gpt-3.5-turbo` (cheaper, faster)
   - Better quality: `gpt-4` (more expensive)
   - Set via environment variable: `OPENAI_MODEL=gpt-4`

## How It Works

- **With API Key**: The system uses OpenAI GPT to generate highly personalized, detailed roadmaps
- **Without API Key**: The system automatically falls back to the comprehensive career database

## Cost Information

- **GPT-3.5-turbo**: ~$0.002 per roadmap (very affordable)
- **GPT-4**: ~$0.03-0.06 per roadmap (higher quality)

Most users will find GPT-3.5-turbo provides excellent results at a fraction of the cost.

## Testing

After setting up your API key, generate a roadmap and check:
1. The roadmap should be highly personalized to your input
2. You'll see an "AI-Generated Roadmap" badge on the results page
3. The roadmap will include specific, actionable tasks tailored to your goals

## Troubleshooting

**Issue**: Roadmaps are generic, not personalized
- **Solution**: Check that your API key is set correctly and the OpenAI package is installed (`pip install openai`)

**Issue**: "OpenAI API error" message
- **Solution**: Verify your API key is valid and you have credits in your OpenAI account

**Issue**: Roadmap generation is slow
- **Solution**: This is normal - AI generation takes 5-15 seconds. Consider using GPT-3.5-turbo for faster responses.

## Security Note

⚠️ **Never commit your API key to version control!**
- The `.env` file is already in `.gitignore`
- Always use environment variables in production
- Rotate your API keys regularly
