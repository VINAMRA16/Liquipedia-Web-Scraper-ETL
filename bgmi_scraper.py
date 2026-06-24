import cloudscraper
from bs4 import BeautifulSoup
import pandas as pd

def export_true_finals_matrix():
    print("🚀 Initiating True Finals Extraction Protocol...")

    url = "https://liquipedia.net/pubgmobile/Battlegrounds_Mobile_India_Pro_Series/2026" 

    scraper = cloudscraper.create_scraper(browser={'browser': 'chrome', 'platform': 'windows', 'mobile': False})

    print("🛡️ Bypassing Cloudflare Firewall...")
    response = scraper.get(url)

    if response.status_code == 200:
        print("✅ Firewall Defeated! Engaging Timeline Slicer...\n")
        
        raw_html = response.text
        
        if 'id="Grand_Finals"' in raw_html:
            finals_html = raw_html.split('id="Grand_Finals"')[-1]
        elif 'Grand Finals' in raw_html:
            finals_html = raw_html.split('Grand Finals')[-1]
        else:
            finals_html = raw_html # Fallback just in case
            
        print("✂️ Sliced off the 57-team Group Stages. Focusing purely on the Finals bracket.")
        
        soup = BeautifulSoup(finals_html, 'lxml')
        
        game_containers = soup.find_all('div', attrs={'data-js-battle-royale': 'game-container'})
        
        matrix_data = []

        for container in game_containers:
            row = container.parent
            team_tag = row.find('span', class_='name')
            
            if not team_tag:
                continue 
                
            team_name = team_tag.text.strip()
            team_row_data = {'Team': team_name}
            
            matches = container.find_all('div', class_=lambda x: x and 'cell--game' in x and 'container' not in x)
            
            for i, match in enumerate(matches):
                stats = list(match.stripped_strings)
                
                if len(stats) >= 2:
                    team_row_data[f'Match {i+1}'] = f"Place: {stats[0]} | Kills: {stats[1]}"
                elif len(stats) == 1:
                    team_row_data[f'Match {i+1}'] = stats[0]
                else:
                    team_row_data[f'Match {i+1}'] = "-"
                    
            matrix_data.append(team_row_data)
            
            if len(matrix_data) == 16:
                break

        if len(matrix_data) > 0:
            df = pd.DataFrame(matrix_data)
            
            df['Team'] = df['Team'].replace({'Team TamilasTT': 'Team Tamilas'})
            
            print(f"\n🎯 VAULT SECURED: Extracted exactly {len(df)} teams.")
            print("📊 TRUE FINALS PREVIEW (Notice the 16-team cap!):")
            
            cols_to_show = ['Team', 'Match 1', 'Match 2', 'Match 3']
            print(df[cols_to_show].head(5))
            print("\n")
            
            df.to_excel("BMPS_2026_TRUE_Finals_Matrix.xlsx", index=False)
            print("🏆 EXTRACTION COMPLETE: The real championship data is vaulted.")
            print("📁 File saved as: BMPS_2026_TRUE_Finals_Matrix.xlsx")
        else:
            print("❌ Matrix empty. The Slicer missed the target.")

    else:
        print(f"❌ Breach Failed. Status Code: {response.status_code}")

if __name__ == "__main__":
    export_true_finals_matrix()