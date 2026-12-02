# Import PyScript DOM browser interface and window object
from pyscript import document, window

# ==========================================
# NAVIGATION (LINKS ALL 4 PAGES USING PYTHON)
# ==========================================
def go_seatwork(event) -> None:
    # Navigate to Seatwork 1 (Homepage)
    window.location.href = "seatwork.html"

def go_skillstest(event) -> None:
    # Navigate to Skills Test (Weather Instruments)
    window.location.href = "skillstest.html"

def go_drill(event) -> None:
    # Navigate to Drill 2 (Club Members Registration)
    window.location.href = "drill.html"

def go_project(event) -> None:
    # Navigate to Project (Meet the Creator)
    window.location.href = "project.html"


# ==========================================
# PROJECT: MEET THE CREATOR
# ==========================================
creator_info = {
    "name": "Atrisha Jay Cañedo",
    "section": "10 - Ruby",
    "hobbies": "Digital arts, web design, Python programming, reading, and listening to music.",
    "dreams": "To blend visual design with software development and build creative, user-friendly applications.",
    "quote": '"Creativity is intelligence having fun." — Albert Einstein'
}

def display_creator(event=None) -> None:
    # Check if the creator elements exist on the current page (project.html)
    name_el = document.getElementById("creator-name")
    if name_el:
        # Populate creator profile fields using getElementById()
        name_el.innerHTML = f"<strong>{creator_info['name']}</strong><br>{creator_info['section']}"
        document.getElementById("creator-hobbies").innerText = creator_info["hobbies"]
        document.getElementById("creator-dreams").innerText = creator_info["dreams"]
        document.getElementById("creator-quote").innerHTML = f"<em>{creator_info['quote']}</em>"

# Automatically populate Meet the Creator when project.html loads
display_creator()


# ==========================================
# DRILL 2: SCHOOL CLUB MEMBERS
# ==========================================
grade_7 = {"Jean Evangelista", "Atrisha Cañedo", "Diego Concengo"}
grade_8 = {"Anissa Manaloto", "Rodolfo Lao", "Sabine Agacita"}
grade_9 = {"Marc Catu", "Raven Denum", "Maria Coronel"}
grade_10 = {"Amanda Gadia", "Alessandra Cañaveral", "Gabriel Natividad"}

# Function triggered by button py-click event
def add_member(event) -> None:
    # Retrieve first name and last name input values from text boxes
    first_name = document.getElementById("first-name").value.strip().title()
    last_name = document.getElementById("last-name").value.strip().title()
    
    # Combine first and last names into a full name string
    full_name = f"{first_name} {last_name}"
    
    # Put the new member in a dedicated set
    new_member_set = {full_name}
    
    # Use set union operator to combine all grade sets + new member into one master set
    all_members = grade_7 | grade_8 | grade_9 | grade_10 | new_member_set
    
    # Sort alphabetically and join with line breaks as specified
    members_list = "<br>".join(sorted(all_members))
    
    # Calculate total count of members using len()
    total_count = len(all_members)

    output_html = f"""
    <strong>Total Members: {total_count}</strong><br><br>
    {members_list}
    """
    
    # Display the updated member list in the result area
    document.getElementById("result-area").innerHTML = output_html


# ==========================================
# SEATWORK 1: CLUB MEMBER CHECKER
# ==========================================
def get_club_members() -> list:
    # List of official club members
    return [
        "Jean Evangelista",
        "Atrisha Cañedo",
        "Anissa Manaloto",
        "Marc Catu",
        "Amanda Gadia",
        "Alessandra Cañaveral"
    ]


def get_user_inputs() -> tuple:
    # Retrieve, trim whitespace, and format input values to Title Case
    first_name = document.getElementById("first-name").value.strip().title()
    last_name = document.getElementById("last-name").value.strip().title()
    
    # Combine first and last names for full roster verification
    full_name = f"{first_name} {last_name}"
    return full_name, first_name


def build_response_messages(first_name: str) -> list:
    # Index 0 = non-member message, Index 1 = member message
    return [
        f"Sorry {first_name}, your name is not on the list.",
        f"Congratulations {first_name}! You are now part of the Arts club."
    ]


def display_result(message: str, is_member: bool) -> None:
    # Target the result display element and update its text
    result_area = document.getElementById("result-area")
    result_area.innerText = message

    # Styling palettes mapped by boolean index (0 = False, 1 = True)
    backgrounds = ["rgba(245, 222, 220, 0.95)", "rgba(220, 238, 228, 0.95)"]
    text_colors = ["#8c4a55", "#2d523e"]
    borders = ["1px solid rgba(140, 74, 85, 0.2)", "1px solid rgba(45, 82, 62, 0.2)"]

    # Convert boolean membership status to list index and apply styles
    status_index = int(is_member)
    result_area.style.background = backgrounds[status_index]
    result_area.style.color = text_colors[status_index]
    result_area.style.border = borders[status_index]


def check_membership(event) -> None:
    # Load the club roster and user inputs
    club_members = get_club_members()
    full_name, first_name = get_user_inputs()

    # Check if the full name exists in the official member list
    is_member = full_name in club_members

    # Select the matching feedback message and display it on the page
    messages = build_response_messages(first_name)
    final_message = messages[int(is_member)]
    display_result(final_message, is_member)


# ==========================================
# SKILLS TEST: WEATHER INSTRUMENTS DIRECTORY
# ==========================================
# Dictionary storing the predetermined weather instruments dataset
weather_instruments = {
    "thermometer": {
        "name": "Thermometer",
        "measures": "Air Temperature",
        "unit": "Degrees Celsius (°C)",
        "purpose": "Measures how hot or cold the air is."
    },
    "barometer": {
        "name": "Barometer",
        "measures": "Atmospheric Pressure",
        "unit": "Hectopascals (hPa)",
        "purpose": "Measures air pressure to help monitor weather changes."
    },
    "anemometer": {
        "name": "Anemometer",
        "measures": "Wind Speed",
        "unit": "Kilometers per hour (km/h)",
        "purpose": "Measures how fast the wind is blowing."
    },
    "hygrometer": {
        "name": "Hygrometer",
        "measures": "Relative Humidity",
        "unit": "Percent (%)",
        "purpose": "Measures the amount of moisture in the air."
    },
    "rain gauge": {
        "name": "Rain Gauge",
        "measures": "Rainfall",
        "unit": "Millimeters (mm)",
        "purpose": "Measures the amount of rainfall in an area."
    },
    "wind vane": {
        "name": "Wind Vane",
        "measures": "Wind Direction",
        "unit": "Cardinal Directions",
        "purpose": "Identifies the direction from which the wind is blowing."
    },
    "weather balloon": {
        "name": "Weather Balloon",
        "measures": "Atmospheric Conditions",
        "unit": "Varies",
        "purpose": "Collects atmospheric data at different altitudes."
    },
    "pyranometer": {
        "name": "Pyranometer",
        "measures": "Solar Radiation",
        "unit": "Watts per square meter (W/m²)",
        "purpose": "Measures incoming solar radiation."
    }
}

# Default fallback dictionary for instruments not found
not_found_data = {
    "name": "Not Found",
    "measures": "N/A",
    "unit": "N/A",
    "purpose": "The entered weather instrument is not included in the dataset."
}

def search_instrument(event) -> None:
    # Get user input using getElementById(), strip extra spaces, and convert to lowercase
    raw_input = document.getElementById("instrument-input").value
    query = raw_input.strip().lower()
    
    # Retrieve the instrument dictionary using .get() with the default fallback
    result = weather_instruments.get(query, not_found_data)
    
    # Format and display the output in the HTML result area using getElementById()
    output_html = (
        f"<strong>Weather Instrument:</strong> {result.get('name')}<br>"
        f"<strong>What It Measures:</strong> {result.get('measures')}<br>"
        f"<strong>Unit of Measurement:</strong> {result.get('unit')}<br>"
        f"<strong>Purpose:</strong> {result.get('purpose')}"
    )
    
    document.getElementById("result-area").innerHTML = output_html