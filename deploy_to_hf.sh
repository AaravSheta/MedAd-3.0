#!/bin/bash
# Deploy Med AD to Hugging Face Spaces

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m' # No Color

echo -e "${GREEN}═══════════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}   🚀 Med AD - Hugging Face Spaces Deployment Script${NC}"
echo -e "${GREEN}═══════════════════════════════════════════════════════════════${NC}"

# Check if huggingface-cli is installed
if ! command -v huggingface-cli &> /dev/null; then
    echo -e "${YELLOW}Installing Hugging Face CLI...${NC}"
    pip install huggingface_hub
fi

# Get HF username
echo ""
echo -e "${YELLOW}Enter your Hugging Face username:${NC}"
read HF_USERNAME

# Get Space name
echo -e "${YELLOW}Enter your Space name (e.g., medad-app):${NC}"
read SPACE_NAME

# Full space path
SPACE_PATH="$HF_USERNAME/$SPACE_NAME"

echo ""
echo -e "${GREEN}Creating Space: $SPACE_PATH${NC}"

# Login to Hugging Face
echo -e "${YELLOW}Logging in to Hugging Face...${NC}"
huggingface-cli login

# Create the space
echo -e "${YELLOW}Creating Hugging Face Space...${NC}"
huggingface-cli repo create "$SPACE_NAME" --type space --space_sdk docker

# Add HF remote
echo -e "${YELLOW}Adding Hugging Face remote...${NC}"
git remote remove huggingface 2>/dev/null
git remote add huggingface "https://huggingface.co/spaces/$SPACE_PATH"

# Commit all changes
echo -e "${YELLOW}Committing changes...${NC}"
git add .
git commit -m "Deploy to Hugging Face Spaces" 2>/dev/null || echo "No new changes to commit"

# Push to Hugging Face
echo -e "${YELLOW}Pushing to Hugging Face Spaces...${NC}"
git push huggingface main

echo ""
echo -e "${GREEN}═══════════════════════════════════════════════════════════════${NC}"
echo -e "${GREEN}   ✅ Deployment Complete!${NC}"
echo -e "${GREEN}═══════════════════════════════════════════════════════════════${NC}"
echo ""
echo -e "${GREEN}🌐 Your app will be available at:${NC}"
echo -e "${YELLOW}   https://huggingface.co/spaces/$SPACE_PATH${NC}"
echo ""
echo -e "${GREEN}Note: It may take 2-5 minutes for the Space to build and deploy.${NC}"
echo -e "${GREEN}You can check the build logs at the URL above.${NC}"
