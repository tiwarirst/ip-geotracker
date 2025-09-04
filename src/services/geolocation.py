"""
Geolocation service for IP tracking.
"""

import requests

def get_ip_details(ip):
    """
    Get geolocation data for an IP address.
    
    Args:
        ip (str): The IP address to look up
        
    Returns:
        dict: The geolocation data
    """
    try:
        response = requests.get(f"http://ip-api.com/json/{ip}")
        return response.json()
    except:
        return {"status": "fail", "message": "Error fetching data"}
