from flask import Flask, render_template

app = Flask(__name__)

# Λίστα χωριών με συντεταγμένες
villages = [
        {"type": "Feature", "properties": {"name": "Άγιος Γερμανός"}, "geometry": {"type": "Point", "coordinates": [21.1594862, 40.8398820]}},
        {"type": "Feature", "properties": {"name": "Λαιμός"}, "geometry": {"type": "Point", "coordinates": [21.1404934, 40.8358908]}},
        {"type": "Feature", "properties": {"name": "Μηλεώνας"}, "geometry": {"type": "Point", "coordinates": [21.1342238, 40.8256759]}},
        {"type": "Feature", "properties": {"name": "Πλατύ"}, "geometry": {"type": "Point", "coordinates": [21.1320201, 40.8133514]}},
        {"type": "Feature", "properties": {"name": "Λευκώνας"}, "geometry": {"type": "Point", "coordinates": [21.1398739, 40.7894808]}},
        {"type": "Feature", "properties": {"name": "Καλλιθέα"}, "geometry": {"type": "Point", "coordinates": [21.1539712, 40.7980776]}},
        {"type": "Feature", "properties": {"name": "Καρυές"}, "geometry": {"type": "Point", "coordinates": [21.1492230, 40.7617322]}},
        {"type": "Feature", "properties": {"name": "Οξυά"}, "geometry": {"type": "Point", "coordinates": [21.1312881, 40.7406623]}},
        {"type": "Feature", "properties": {"name": "Μικρολίμνη"}, "geometry": {"type": "Point", "coordinates": [21.1155900, 40.7451632]}},
        {"type": "Feature", "properties": {"name": "Τρίγωνο"}, "geometry": {"type": "Point", "coordinates": [21.2042842, 40.7410328]}},
        {"type": "Feature", "properties": {"name": "Πράσινο"}, "geometry": {"type": "Point", "coordinates": [21.1975309, 40.7247116]}},
        {"type": "Feature", "properties": {"name": "Κώτας"}, "geometry": {"type": "Point", "coordinates": [21.1707301, 40.6946198]}},
        {"type": "Feature", "properties": {"name": "Βατοχώρι"}, "geometry": {"type": "Point", "coordinates": [21.1485663, 40.6707098]}},
        {"type": "Feature", "properties": {"name": "Κρυσταλλοπηγή"}, "geometry": {"type": "Point", "coordinates": [21.0843608, 40.6362285]}},
        {"type": "Feature", "properties": {"name": "Ανταρτικό"}, "geometry": {"type": "Point", "coordinates": [21.2066291, 40.7584718]}},
        {"type": "Feature", "properties": {"name": "Πισοδέρη"}, "geometry": {"type": "Point", "coordinates": [21.2481307, 40.7862908]}},
        {"type": "Feature", "properties": {"name": "Ψαράδες"}, "geometry": {"type": "Point", "coordinates": [21.0317746, 40.8297848]}},
        {"type": "Feature", "properties": {"name": "Άγιος Αχίλλειος"}, "geometry": {"type": "Point", "coordinates": [21.0787698, 40.7883089]}},
        {"type": "Feature", "properties": {"name": "Πύλη"}, "geometry": {"type": "Point", "coordinates": [21.0388020, 40.7762954]}},
        {"type": "Feature", "properties": {"name": "Βροντερό"}, "geometry": {"type": "Point", "coordinates": [21.0168505, 40.7416621]}}
    ]

@app.route('/')
def index():
    return render_template('index.html', villages=villages, center_lat=40.765461, center_lon=21.133029)

if __name__ == "__main__":
    app.run(debug=True)