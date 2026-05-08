import requests
from flask import current_app
from datetime import datetime

def fetch_capcut_templates(category=None):
    """
    Fetch templates from CapCut API
    
    Categories: 'captions', 'filters', 'transitions', 'effects', 'layouts'
    """
    api_key = current_app.config.get('CAPCUT_API_KEY')
    api_url = current_app.config.get('CAPCUT_API_URL')
    
    if not api_key:
        raise Exception("CapCut API key not configured")
    
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    params = {}
    if category:
        params['category'] = category
    
    try:
        response = requests.get(
            f"{api_url}/templates",
            headers=headers,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        
        templates_data = response.json()
        
        # Parse and structure templates
        templates = []
        for item in templates_data.get('data', []):
            templates.append({
                'id': item.get('id'),
                'name': item.get('name'),
                'description': item.get('description'),
                'category': item.get('category'),
                'thumbnail': item.get('thumbnail_url'),
                'preview_image': item.get('preview_url'),
                'duration': item.get('duration'),
                'source': 'capcut'
            })
        
        return templates
    
    except requests.exceptions.RequestException as e:
        raise Exception(f"CapCut API error: {str(e)}")

def fetch_canva_templates(category=None):
    """
    Fetch templates from Canva API
    
    Categories: 'social_media', 'presentations', 'marketing', 'designs'
    """
    api_key = current_app.config.get('CANVA_API_KEY')
    api_url = current_app.config.get('CANVA_API_URL')
    
    if not api_key:
        raise Exception("Canva API key not configured")
    
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    params = {
        'query': category if category else 'social media templates'
    }
    
    try:
        response = requests.get(
            f"{api_url}/templates/search",
            headers=headers,
            params=params,
            timeout=10
        )
        response.raise_for_status()
        
        templates_data = response.json()
        
        # Parse and structure templates
        templates = []
        for item in templates_data.get('templates', []):
            templates.append({
                'id': item.get('id'),
                'name': item.get('title'),
                'description': item.get('description'),
                'category': category or 'social_media',
                'thumbnail': item.get('thumbnail'),
                'preview_image': item.get('thumbnail'),
                'source': 'canva',
                'url': item.get('url')
            })
        
        return templates
    
    except requests.exceptions.RequestException as e:
        raise Exception(f"Canva API error: {str(e)}")

def apply_capcut_template(content_id, template_id, edits):
    """Apply CapCut template to content"""
    api_key = current_app.config.get('CAPCUT_API_KEY')
    api_url = current_app.config.get('CAPCUT_API_URL')
    
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        'content_id': content_id,
        'template_id': template_id,
        'edits': edits
    }
    
    try:
        response = requests.post(
            f"{api_url}/apply-template",
            headers=headers,
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to apply CapCut template: {str(e)}")

def apply_canva_template(content_id, template_id, edits):
    """Apply Canva template to content"""
    api_key = current_app.config.get('CANVA_API_KEY')
    api_url = current_app.config.get('CANVA_API_URL')
    
    headers = {
        'Authorization': f'Bearer {api_key}',
        'Content-Type': 'application/json'
    }
    
    payload = {
        'content_id': content_id,
        'template_id': template_id,
        'edits': edits
    }
    
    try:
        response = requests.post(
            f"{api_url}/apply-template",
            headers=headers,
            json=payload,
            timeout=30
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        raise Exception(f"Failed to apply Canva template: {str(e)}")
