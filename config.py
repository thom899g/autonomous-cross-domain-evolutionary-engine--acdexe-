"""
Configuration management for ACDExE with validation and environment variable support.
Architectural Choice: Using Pydantic for runtime type validation to prevent configuration
errors that could cause silent failures in production.
"""
import os
from typing import List, Optional
from pydantic import BaseSettings, Field, validator
from