"""
Agent to handle rolling averages, pace, and usage.

"""
from datetime import datetime, timedelta
import math

from base_agent import BaseAgent, PlayerGameContext, AgentSignal

class StatsAgent(BaseAgent):
    AGENT_NAME = "stats_agent"
"""
This agent will super in the analyze function from the base class. 
We will continue development once the data layer is siphoned and wired up. 

"""


