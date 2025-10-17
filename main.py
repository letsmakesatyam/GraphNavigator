import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.widgets import TextBox, Button
import random
import tkinter as tk
from tkinter import messagebox

# === City Areas & Locations with details ===
city_areas = {
    "Downtown": {
        "The Nexus Tower": {"address": "123 Main St, Downtown", "contact": "555-0101"},
        "Sterling Bank HQ": {"address": "45 Financial Ave, Downtown", "contact": "555-0102"},
        "City Hall": {"address": "100 Civic Plaza, Downtown", "contact": "555-0103"},
        "The Grand Biltmore Hotel": {"address": "2000 Grand Blvd, Downtown", "contact": "555-0104"},
        "The MOMA Gallery": {"address": "789 Art Way, Downtown", "contact": "555-0105"},
        "Archival Library": {"address": "15 Knowledge Lane, Downtown", "contact": "555-0106"},
        "Metropolis Fashion Mall": {"address": "500 Shoppers Row, Downtown", "contact": "555-0107"}
    },
    "Residential": {
        "Oakwood Estates": {"address": "300 Oakwood Dr, Residential", "contact": "555-0201"},
        "Maplewood Towers": {"address": "50 Maplewood Rd, Residential", "contact": "555-0202"},
        "Willow Creek Condos": {"address": "12 Willow Creek Blvd, Residential", "contact": "555-0203"},
        "Victory Park": {"address": "150 Park Rd, Residential", "contact": "555-0204"},
        "The Daily Grind Cafe": {"address": "10 Cafe St, Residential", "contact": "555-0205"},
        "FreshMart Grocery": {"address": "50 Market Ave, Residential", "contact": "555-0206"},
        "The Laundromat": {"address": "20 Suds Way, Residential", "contact": "555-0207"}
    },
    "Industrial Zone": {
        "Sigma Robotics Plant": {"address": "900 Industrial Ave, Industrial", "contact": "555-0301"},
        "Global Logistics Hub": {"address": "1000 Cargo Rd, Industrial", "contact": "555-0302"},
        "Atlas Storage Facility": {"address": "800 Storage Way, Industrial", "contact": "555-0303"},
        "Quantum Tech Campus": {"address": "1200 Tech Dr, Industrial", "contact": "555-0304"}
    },
    "Suburban Area": {
        "The Cornerstone Grill": {"address": "45 Grill Rd, Suburban", "contact": "555-0401"},
        "Central Sports Dome": {"address": "777 Sports Rd, Suburban", "contact": "555-0402"},
        "Riverside High School": {"address": "250 School St, Suburban", "contact": "555-0403"},
        "Ascend Community College": {"address": "150 College Ave, Suburban", "contact": "555-0404"},
        "The Village Shopping Plaza": {"address": "300 Plaza Dr, Suburban", "contact": "555-0405"}
    },
    "Medical District": {
        "St. Jude's General Hospital": {"address": "3000 Health Blvd, Medical", "contact": "555-0501"},
        "Precision Specialty Clinic": {"address": "3020 Health Blvd, Medical", "contact": "555-0502"},
        "Apex Pharmacy": {"address": "3010 Health Blvd, Medical", "contact": "555-0503"},
        "Biotech Research Lab": {"address": "3050 Health Blvd, Medical", "contact": "555-0504"}
    },
    "Entertainment Hub": {
        "CineMax Complex": {"address": "100 Entertainment Wy, Entertainment", "contact": "555-0601"},
        "StrikeZone Lanes": {"address": "110 Entertainment Wy, Entertainment", "contact": "555-0602"},
        "The Blue Note Club": {"address": "120 Entertainment Wy, Entertainment", "contact": "555-0603"},
        "Pixel Palace Arcade": {"address": "130 Entertainment Wy, Entertainment", "contact": "555-0604"},
        "Sam's Food Court": {"address": "140 Entertainment Wy, Entertainment", "contact": "555-0605"},
        "The Culinary Commons": {"address": "150 Entertainment Wy, Entertainment", "contact": "555-0606"}
    },
    "Parks & Recreation": {
        "National Botanical Gardens": {"address": "500 Garden Rd, Parks", "contact": "555-0701"},
        "Afton Riverside Park": {"address": "200 River Trail, Parks", "contact": "555-0702"},
        "City Zoo": {"address": "100 Zoo Ln, Parks", "contact": "555-0703"},
        "Skyline Hiking Trails": {"address": "Trailhead 1, Parks", "contact": "555-0704"},
        "Dog Agility Course": {"address": "800 Canine Blvd, Parks", "contact": "555-0705"}
    },
    "Education Campus": {
        "Metropolitan University": {"address": "50 University Ave, Education", "contact": "555-0801"},
        "Student Union Dorms": {"address": "75 Campus Blvd, Education", "contact": "555-0802"},
        "Advanced Science Hall": {"address": "80 Sci-Tech Way, Education", "contact": "555-0803"},
        "The Great Lecture Hall": {"address": "85 Campus Dr, Education", "contact": "555-0804"},
        "The Campus Cafe": {"address": "90 Campus Dr, Education", "contact": "555-0805"}
    },
    "Transport Hub": {
        "Grand Central Metro": {"address": "500 Transit Rd, Transport", "contact": "555-0901"},
        "Regional Bus Terminal": {"address": "550 Transit Rd, Transport", "contact": "555-0902"},
        "Union Train Station": {"address": "600 Transit Rd, Transport", "contact": "555-0903"},
        "SkyLink Airport Shuttle": {"address": "Airport Transfer, Transport", "contact": "555-0904"}
    },
    "Shopping & Dining": {
        "Versailles Luxury Boutiques": {"address": "100 Boutique Row, Shopping", "contact": "555-1001"},
        "Heritage Farmers Market": {"address": "200 Market Pl, Shopping", "contact": "555-1002"},
        "The Michelin Gourmet": {"address": "300 Gourmet St, Shopping", "contact": "555-1003"},
        "Velocity Fast Food": {"address": "400 Fast Food Dr, Shopping", "contact": "555-1004"}
    }
}

location_details = {}
for area, details in city_areas.items():
    for name, info in details.items():
        location_details[name] = info

locations = list(location_details.keys())

# === Graph Setup ===
G = nx.Graph()
for loc in locations:
    G.add_node(loc)

# === Add edges with weights ===
edges = []
for area, details in city_areas.items():
    locs = list(details.keys())
    for i in range(len(locs)):
        for j in range(i + 1, len(locs)):
            edges.append((locs[i], locs[j], random.randint(100, 800)))

inter_area_connections = [
    ("The Nexus Tower", "Grand Central Metro", 500),
    ("Sterling Bank HQ", "Regional Bus Terminal", 700),
    ("The Cornerstone Grill", "The Village Shopping Plaza", 300),
    ("Riverside High School", "Ascend Community College", 250),
    ("St. Jude's General Hospital", "Apex Pharmacy", 150),
    ("CineMax Complex", "Sam's Food Court", 100),
    ("National Botanical Gardens", "Afton Riverside Park", 600),
    ("Metropolitan University", "Student Union Dorms", 100),
    ("Sigma Robotics Plant", "Global Logistics Hub", 400),
    ("Oakwood Estates", "FreshMart Grocery", 200),
    ("Metropolis Fashion Mall", "Versailles Luxury Boutiques", 300),
    ("The Michelin Gourmet", "The Grand Biltmore Hotel", 200),
    ("Grand Central Metro", "SkyLink Airport Shuttle", 1500),
    ("The Village Shopping Plaza", "Grand Central Metro", 900),
    ("Victory Park", "The Daily Grind Cafe", 180),
    ("Quantum Tech Campus", "Sterling Bank HQ", 1000),
    ("Atlas Storage Facility", "Regional Bus Terminal", 800),
    ("The MOMA Gallery", "Archival Library", 250)
]
edges.extend(inter_area_connections)

for _ in range(50):
    u, v = random.sample(locations, 2)
    if not G.has_edge(u, v) and u != v:
        edges.append((u, v, random.randint(500, 3000)))

for u, v, w in edges:
    G.add_edge(u, v, weight=w)

# === Manual positions for city layout ===
pos = {
    "The Nexus Tower": (0, 0), "Sterling Bank HQ": (0.5, 0.2), "City Hall": (-0.3, 0.1),
    "The Grand Biltmore Hotel": (0.2, -0.3), "The MOMA Gallery": (-0.1, -0.4), "Archival Library": (0.4, -0.5),
    "Metropolis Fashion Mall": (0.7, -0.1), "Oakwood Estates": (-1.5, 1.0), "Maplewood Towers": (-1.8, 1.3),
    "Willow Creek Condos": (-1.2, 1.6), "Victory Park": (-2.0, 0.8), "The Daily Grind Cafe": (-1.3, 0.7),
    "FreshMart Grocery": (-1.7, 0.5), "The Laundromat": (-1.0, 1.3), "Sigma Robotics Plant": (1.5, -1.0),
    "Global Logistics Hub": (1.8, -1.3), "Atlas Storage Facility": (1.2, -1.6), "Quantum Tech Campus": (2.0, -0.8),
    "The Cornerstone Grill": (2.5, 0.5), "Central Sports Dome": (2.8, 0.8), "Riverside High School": (2.2, 1.1),
    "Ascend Community College": (2.7, 1.3), "The Village Shopping Plaza": (2.3, 0.3), "St. Jude's General Hospital": (1.0, 1.8),
    "Precision Specialty Clinic": (1.3, 2.1), "Apex Pharmacy": (0.7, 2.0), "Biotech Research Lab": (1.5, 2.3),
    "CineMax Complex": (-1.0, -1.0), "StrikeZone Lanes": (-1.3, -1.3), "The Blue Note Club": (-0.7, -1.5),
    "Pixel Palace Arcade": (-1.5, -0.7), "Sam's Food Court": (-0.8, -1.8), "The Culinary Commons": (-1.7, -1.5),
    "National Botanical Gardens": (-2.5, 0), "Afton Riverside Park": (-3.0, -0.3), "City Zoo": (-2.8, 0.5),
    "Skyline Hiking Trails": (-3.2, 0.2), "Dog Agility Course": (-2.2, -0.2), "Metropolitan University": (0, 2.5),
    "Student Union Dorms": (0.3, 2.8), "Advanced Science Hall": (-0.3, 2.7), "The Great Lecture Hall": (0.1, 3.0),
    "The Campus Cafe": (-0.1, 2.2), "Grand Central Metro": (0.8, 0.9), "Regional Bus Terminal": (1.2, 0.5),
    "Union Train Station": (-0.5, -0.8), "SkyLink Airport Shuttle": (3.5, -0.5), "Versailles Luxury Boutiques": (0.9, -0.3),
    "Heritage Farmers Market": (0.5, -0.9), "The Michelin Gourmet": (-0.2, -0.7), "Velocity Fast Food": (1.0, -0.7)
}

# === Draw graph function ===
fig, ax = plt.subplots(figsize=(20, 10))
plt.subplots_adjust(bottom=0.25)

axbox_output = plt.axes([0.1, 0.05, 0.8, 0.05])
text_output = TextBox(axbox_output, '', initial='')
text_output.set_active(False)

def draw_graph(path_edges=None):
    ax.clear()
    
    nx.draw(G, pos, with_labels=True, 
            node_size=50, node_color="darkblue",
            font_size=8, font_color='black', font_weight="bold", 
            ax=ax, edge_color='lightgray', alpha=0.5)

    area_pos = {
        "Downtown": (0.2, -0.8), "Residential": (-1.5, 1.8), "Industrial Zone": (1.5, -1.8),
        "Suburban Area": (2.5, 1.5), "Medical District": (1.0, 2.5), "Entertainment Hub": (-1.2, -2.0),
        "Parks & Recreation": (-3.0, -0.5), "Education Campus": (0, 3.2), "Transport Hub": (1.5, 1.0),
        "Shopping & Dining": (0.5, -1.2)
    }
    for area, coords in area_pos.items():
        ax.text(coords[0], coords[1], area, fontsize=12, color='darkgreen',
                bbox=dict(facecolor='lightgreen', alpha=0.3, edgecolor='none', boxstyle='round,pad=0.5'),
                horizontalalignment='center', verticalalignment='center')


    if path_edges:
        nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color='red', width=3, ax=ax)
        path_nodes = list(set([node for edge in path_edges for node in edge]))
        nx.draw_networkx_nodes(G, pos, nodelist=path_nodes, node_color='red', node_size=150, ax=ax)

    plt.title("City Navigator: Shortest Path Finder (Zoomable Map)", size=18)
    plt.axis('off')
    plt.draw()

draw_graph()

# === Shortest Path Function ===
def show_path(start, end):
    start = start.strip().title()
    end = end.strip().title()

    if start not in G.nodes or end not in G.nodes:
        text_output.set_val(f"Invalid locations: '{start}' or '{end}'. Please check spelling.")
        return
    
    try:
        path = nx.shortest_path(G, source=start, target=end, weight='weight')
        path_edges = list(zip(path, path[1:]))
        total_distance = sum(G[u][v]['weight'] for u, v in path_edges)
        
        output_message = f"Path Found: {path} | Total Distance: {total_distance} m ({total_distance/1000:.2f} km)"
        text_output.set_val(output_message)
        
        draw_graph(path_edges)
    except nx.NetworkXNoPath:
        text_output.set_val(f"No path exists between {start} and {end}.")
        draw_graph()

# === Click event handler ===
# Initialize Tkinter
root = tk.Tk()
root.withdraw() # Hide the main window

def on_click(event):
    if event.inaxes != ax:
        return

    click_pos = (event.xdata, event.ydata)

    for node, coords in pos.items():
        distance = ((coords[0] - click_pos[0])**2 + (coords[1] - click_pos[1])**2)**0.5
        
        if distance < 0.2:
            details = location_details.get(node)
            if details:
                message = (
                    f"Name: {node}\n"
                    f"Address: {details['address']}\n"
                    f"Contact: {details['contact']}"
                )
                messagebox.showinfo("Location Details", message)
            return

fig.canvas.mpl_connect('button_press_event', on_click)

# === UI Widgets ===
axbox_start = plt.axes([0.1, 0.17, 0.3, 0.05])
axbox_end = plt.axes([0.6, 0.17, 0.3, 0.05])
text_start = TextBox(axbox_start, 'Start:')
text_end = TextBox(axbox_end, 'End:')

def submit(event):
    show_path(text_start.text, text_end.text)

axbutton = plt.axes([0.45, 0.17, 0.1, 0.05])
button = Button(axbutton, 'Show Path')
button.on_clicked(submit)

plt.show()

