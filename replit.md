# Aurora Discord Bot

## Overview

Aurora (Aurorabot) is a Discord bot built with discord.py that provides slash command functionality for sending formatted embed messages. The bot uses Discord's modern interaction system (slash commands) to allow users to create and send customized embedded messages with configurable titles, descriptions, and colors.

## Recent Changes (October 6, 2025)
- Implemented /send slash command with full embed support
- Added HEX color validation and conversion (supports both #RRGGBB and RRGGBB formats)
- Configured workflow for automatic bot startup
- Set up secure token storage via DISCORD_BOT_TOKEN environment variable
- Bot successfully tested and verified working in Discord

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Bot Architecture
- **Framework**: discord.py library with app_commands extension for slash command support
- **Design Pattern**: Event-driven architecture using Discord's gateway events
- **Command System**: Discord slash commands (application commands) with automatic synchronization on startup
- **Rationale**: Slash commands provide a modern, user-friendly interface with built-in parameter validation and discoverability directly in Discord's UI

### Core Components

**AuroraBotClient (Custom Discord Client)**
- Extends discord.Client with slash command tree integration
- Implements setup_hook for automatic command synchronization with Discord API
- Uses default Discord intents (minimal permissions approach)
- **Rationale**: Custom client class provides centralized command tree management and lifecycle hooks

**Command: /send**
- Creates and sends Discord embeds with customizable parameters
- Validates and converts HEX color codes (supports both #RRGGBB and RRGGBB formats)
- Automatically adds footer attribution showing who sent the message
- **Rationale**: Embeds provide rich, visually appealing messages that stand out in Discord channels

### Authentication & Security
- Bot token authentication via environment variable
- Discord's OAuth2 flow handled by discord.py library
- **Rationale**: Environment-based token storage prevents hardcoding sensitive credentials

## External Dependencies

### Discord API
- **discord.py library**: Primary framework for Discord bot functionality
- Handles WebSocket connections, event dispatching, and API interactions
- Provides slash command registration and synchronization

### Environment Configuration
- Bot token expected from environment variables (standard Discord bot pattern)
- No database or persistent storage currently implemented
- **Rationale**: Stateless design suitable for simple command execution without data persistence requirements

### Runtime
- Python runtime environment
- No database dependencies
- No additional external APIs or services