Here’s a polished `README.md` tailored to your **CABGOOGLE** project structure and functionality. It assumes the project is designed for route visualization, distance calculation, and map export using OpenRouteService and geospatial data from CSV/Excel.

---

## 📦 CABGOOGLE — Route Mapping & Visualization Toolkit

CABGOOGLE is a Python-based toolkit for visualizing cab routes, calculating total travel distance, and exporting interactive maps. It reads location data from CSV/Excel, computes optimized routes using OpenRouteService, and generates both HTML and PNG map outputs.

---

### 🚀 Features

- 📍 Load cab route coordinates from CSV or Excel
- 🧭 Compute optimized driving routes using OpenRouteService
- 📐 Calculate total travel distance (with return to start)
- 🗺️ Generate interactive HTML maps with Folium
- 🖼️ Export static map images using Selenium
- 📁 Modular config-driven architecture for easy customization

---

### 📁 Project Structure

```
CABGOOGLE/
├── config/
│   └── config.json              # Centralized config file
├── Data/
│   ├── input/
│   │   └── sample_route.csv     # Input route coordinates
│   ├── output/
│   │   └── route_output.csv     # Optional output summary
│   └── Maps/
│       ├── route_map_1.html     # Generated HTML maps
│       └── route_map_2.html
├── Notebooks/                   # Optional Jupyter workflows
├── main.py                      # Main execution script
├── .env                         # Environment variables (e.g., ORS key)
├── README.md                    # Project documentation
└── requirements.txt             # Python dependencies
```

---

### ⚙️ Configuration

Edit `config/config.json` to customize file paths and output locations:

```json
{
  "input_file": "Data/input/sample_route.csv",
  "output_file": "Data/output/route_output.csv",
  "map_html": "Data/Maps/route_map.html",
  "map_image": "Data/Maps/route_map.png"
}
```

---

### 📌 Input Format

CSV should contain ordered coordinates:

```csv
latitude,longitude
17.3850,78.4867
17.4000,78.4800
17.4200,78.4500
```

---

### 🧪 Usage

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Add your OpenRouteService API key to `.env`:
   ```
   ORS_API_KEY=your_key_here
   ```

3. Run the main script:
   ```bash
   python main.py
   ```

---

### 📊 Output

- `route_map.html`: Interactive map with route overlay
- `route_map.png`: Static image of the route
- `route_output.csv`: Optional summary of route and distance
- Console prints total distance in kilometers

---

### 🛠️ Dependencies

- `openrouteservice`
- `pandas`
- `folium`
- `selenium`
- `webdriver-manager`
- `python-dotenv`

---

