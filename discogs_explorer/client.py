"""Discogs API client wrapper"""

import os
from dotenv import load_dotenv
import discogs_client

def get_client():
    """Initialize and return Discogs client"""
    load_dotenv()
    
    token = os.getenv('DISCOGS_TOKEN')
    if not token:
        raise ValueError(
            "No Discogs token found!\n"
            "Create a .env file with your token:\n"
            "DISCOGS_TOKEN=your_token_here\n\n"
            "Get a token at https://www.discogs.com/settings/developers"
        )
    
    # Initialize client with your token
    client = discogs_client.Client(
        'DiscogsCollectionExplorer/1.0',
        user_token=token
    )
    
    return client

def get_user(client):
    """Get authenticated user"""
    try:
        user = client.identity()
        return user
    except Exception as e:
        raise ValueError(f"Failed to authenticate with Discogs: {e}")
