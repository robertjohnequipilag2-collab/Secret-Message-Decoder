import requests
from bs4 import BeautifulSoup

def decode_message(url):
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    table = soup.find("table")
    if not table:
        print("No table found in the document.")
        return

    rows = table.find_all("tr")
    
    header_cells = [cell.get_text(strip=True).lower() for cell in rows[0].find_all(["td", "th"])]
    
    try:
        x_idx = header_cells.index("x-coordinate")
        y_idx = header_cells.index("y-coordinate")
        char_idx = header_cells.index("character")
    except ValueError:
        x_idx, char_idx, y_idx = 0, 1, 2 

    points = []
    max_x = 0
    max_y = 0

    for row in rows[1:]:
        cells = [cell.get_text(strip=True) for cell in row.find_all(["td", "th"])]
        if len(cells) < 3:
            continue
        
        try:
            x = int(cells[x_idx])
            y = int(cells[y_idx])
            char = cells[char_idx]
            
            points.append((x, y, char))
            max_x = max(max_x, x)
            max_y = max(max_y, y)
        except ValueError:
            continue

    grid = [[" " for _ in range(max_x + 1)] for _ in range(max_y + 1)]

    for x, y, char in points:
        grid[y][x] = char

    for row in grid:
        print("".join(row))

decode_message("https://docs.google.com/document/d/e/2PACX-1vSvM5gDlNvt7npYHhp_XfsJvuntUhq184By5xO_pA4b_gCWeXb6dM6ZxwN8rE6S4ghUsCj2VKR21oEP/pub")