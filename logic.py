from discord import ui,ButtonStyle
import sqlite3
from config import DATABASE
class Questions:
    def __init__(self,text, answer_id, options):
        self.text= text
        self.answer_id=answer_id
        self.options=options


    def gen_buttons(self):
        buttons = []
        for i, option in enumerate(self.options):
            if i == self.answer_id:
                buttons.append(ui.Button(label=option, style=ButtonStyle.primary, custom_id=f'correct_{i}'))
            else:
                buttons.append(ui.Button(label=option, style=ButtonStyle.primary, custom_id=f'wrong_{i}'))
        return buttons
def get_new_quiz():
    conn = sqlite3.connect(DATABASE)
    cur = conn.cursor()

    # 1. Fetch random country
    cur.execute('SELECT DISTINCT Country FROM data ORDER BY RANDOM() LIMIT 1')
    row = cur.fetchone()
    country = row[0] if row else 'UK'

    # 2. Fetch the top tool for THAT country
    cur.execute('SELECT "Top AI Tools Used" FROM data WHERE Country = ?', (country,))
    tool_row = cur.fetchone()
    top_tool = tool_row[0] if tool_row else 'ChatGPT'
    
    conn.close()

    # 3. Define the tools list
    AI_tools = ['Bard', 'DALL-E', 'Stable Diffusion', 'Claude', 'Midjourney', 'ChatGPT', 'Synthesia']

    # 4. Return the fresh list of questions
    return [
        Questions(f"Guess the TOP USED AI TOOL in {country}?", AI_tools.index(top_tool) if top_tool in AI_tools else 5, AI_tools),
        Questions("Guess which COUNTRY has the most human-AI collaboration rate?", 2, ['UK', 'USA', 'France', 'Japan', 'South Korea']),
        Questions("Guess which INDUSTRY has the lowest job loss due to AI rate(%)?", 0, ['Legal', 'Education', 'Gaming', 'Healthcare'])
    ]