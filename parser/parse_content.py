from bs4 import BeautifulSoup

def extract_text(html):
    """
    Extract ALL meaningful text content from HTML.
    Captures every visible text element on the page.
    """
    soup = BeautifulSoup(html, 'html.parser')
    
    # Check if this is wrapped JSON/text content (from API responses)
    pre_tag = soup.find('pre')
    if pre_tag and len(soup.get_text(strip=True)) < 10000:  # Likely API response
        return pre_tag.get_text(strip=True)
    
    # Remove script, style, and other non-content elements
    for element in soup(['script', 'style', 'meta', 'link', 'noscript', 'iframe', 'svg', 'path']):
        element.decompose()
    
    # Get main content areas
    main_content = soup.find('body')
    
    if main_content:
        # Extract ALL text with structure preservation
        text_content = []
        
        # Get ALL elements that contain text (comprehensive extraction)
        for element in main_content.find_all(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'li', 'td', 'th', 'div', 'span', 'a', 'strong', 'em', 'b', 'i', 'section', 'article', 'blockquote', 'code', 'pre']):
            text = element.get_text(separator=' ', strip=True)
            
            # Skip empty or very short texts
            if not text or len(text) <= 2:
                continue
            
            # Skip if this text is already captured in a child element
            if element.find_parent(['h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'li', 'td', 'th']):
                # If parent is more specific, skip this div/span to avoid duplication
                if element.name in ['div', 'span', 'a', 'strong', 'em', 'b', 'i', 'section', 'article']:
                    continue
            
            # Add markers for headings
            if element.name.startswith('h'):
                text_content.append(f"\n[{element.name.upper()}] {text}\n")
            elif element.name == 'li':
                text_content.append(f"  • {text}")
            else:
                # Only add if not already in the list (avoid duplicates)
                if text not in text_content:
                    text_content.append(text)
        
        result = '\n'.join(text_content)
    else:
        result = soup.get_text(separator=' ', strip=True)
    
    # Debug: print sample of extracted content
    if len(result) > 0:
        preview = result[:300].replace('\n', ' ')[:150]
        print(f"Sample extracted content: {preview}...")
    
    return result
