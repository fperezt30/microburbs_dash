
from flask import Flask, render_template, request, jsonify
import requests
import json

app = Flask(__name__)

def fetch_property_data():
    """Fetch property data from the API"""
    url = "https://www.microburbs.com.au/report_generator/api/suburb/properties"
    params = {"suburb": "Belmont North", "property_type": "all"}
    headers = {"Authorization": "Bearer test", "Content-Type": "application/json"}
    
    try:
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()  # Raises an HTTPError for bad responses
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")
        return {"results": []}  # Return empty results on error
    except ValueError as e:
        print(f"Error parsing JSON: {e}")
        return {"results": []}


@app.route('/')
def index():
    data = fetch_property_data()
    properties = data.get('results', [])
    return render_template('index.html', properties=properties)

@app.route('/api/properties')
def api_properties():
    """API endpoint that returns filtered properties"""
    data = fetch_property_data()
    properties = data.get('results', [])
    
    # Apply filters from query parameters
    filters = request.args
    
    filtered_properties = properties
    
    # Price filter
    if 'max_price' in filters:
        try:
            max_price = float(filters['max_price'])
            filtered_properties = [p for p in filtered_properties if p.get('price', 0) <= max_price]
        except ValueError:
            pass
    
    # Property type filter
    if 'property_type' in filters and filters['property_type'] != 'all':
        filtered_properties = [p for p in filtered_properties if p.get('property_type') == filters['property_type']]
    
    # Add more filters as needed...
    
    return jsonify(filtered_properties)

if __name__ == '__main__':
    app.run(debug=True)


