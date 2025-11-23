import requests
import re
import pandas as pd
from typing import List, Dict, Optional
import tkinter as tk
from tkinter import scrolledtext
import threading
import customtkinter as ctk

class YouTubeChannelScraper:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://www.googleapis.com/youtube/v3"
    
    def search_channels(self, keyword: str, max_results: int = 100) -> List[Dict]:
        """
        Search channels by keyword
        """
        url = f"{self.base_url}/search"
        params = {
            'part': 'snippet',
            'q': keyword,
            'type': 'channel',
            'maxResults': max_results,
            'key': self.api_key
        }
        
        response = requests.get(url, params=params)
        data = response.json()
        
        channels = []

        for item in data.get('items', []):
            channel_id = item['snippet']['channelId']
            channel_info = self.get_channel_details(channel_id)

            if channel_info:
                channels.append(channel_info)
        
        return channels
    
    def get_channel_details(self, channel_id: str) -> Optional[Dict]:
        """
        Get detailed channel information
        """
        url = f"{self.base_url}/channels"
        params = {
            'part': 'snippet,statistics',
            'id': channel_id,
            'key': self.api_key
        }
        
        response = requests.get(url, params=params)
        data = response.json()
        
        if data.get('items'):
            channel = data['items'][0]
            return {
                'id': channel_id,
                'title': channel['snippet']['title'],
                'description': channel['snippet']['description'],
                'subscribers': channel['statistics'].get('subscriberCount', 0),
                'video_count': channel['statistics'].get('videoCount', 0),
                'url': f"https://www.youtube.com/channel/{channel_id}"
            }
        return None
    
    def extract_email_from_description(self, description: str) -> Optional[str]:
        """
        Extract email from channel description
        """
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, description)

        return emails[0] if emails else None

class ScraperApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("YouTube Channel Scraper")
        self.geometry("800x600")
        
        self.scraper = None
        self.channels_data = []
        
        self.setup_ui()
    
    def setup_ui(self):
        """
        Setup user interface
        """
        main_frame = ctk.CTkFrame(self)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        ctk.CTkLabel(main_frame, text="Keywords:").pack(anchor="w")
        self.keyword_entry = ctk.CTkEntry(main_frame, width=400)
        self.keyword_entry.pack(fill="x", pady=(5, 15))
        
        ctk.CTkLabel(main_frame, text="YouTube API Key:").pack(anchor="w")
        self.api_key_entry = ctk.CTkEntry(main_frame, width=400, show="*")
        self.api_key_entry.pack(fill="x", pady=(5, 15))
        
        button_frame = ctk.CTkFrame(main_frame)
        button_frame.pack(fill="x", pady=10)
        
        self.search_btn = ctk.CTkButton(
            button_frame, 
            text="Start Search", 
            command=self.start_search
        )
        self.search_btn.pack(side="left", padx=(0, 10))
        
        self.export_btn = ctk.CTkButton(
            button_frame, 
            text="Export to CSV", 
            command=self.export_to_csv,
            state="disabled"
        )
        self.export_btn.pack(side="left")
        
        self.progress = ctk.CTkProgressBar(main_frame)
        self.progress.pack(fill="x", pady=10)
        self.progress.set(0)
        
        ctk.CTkLabel(main_frame, text="Execution Log:").pack(anchor="w")
        self.log_text = scrolledtext.ScrolledText(
            main_frame, 
            height=15,
            wrap=tk.WORD
        )
        self.log_text.pack(fill="both", expand=True, pady=(5, 0))
    
    def log(self, message: str):
        """
        Add message to log
        """
        self.log_text.insert(tk.END, f"{message}\n")
        self.log_text.see(tk.END)
        self.update()
    
    def start_search(self):
        """
        Start search in separate thread
        """
        keyword = self.keyword_entry.get().strip()
        api_key = self.api_key_entry.get().strip()
        
        if not keyword or not api_key:
            self.log("Error: Please fill all fields")
            return
        
        self.search_btn.configure(state="disabled")
        self.export_btn.configure(state="disabled")
        
        thread = threading.Thread(target=self.search_thread, args=(keyword, api_key))
        thread.daemon = True
        thread.start()
    
    def search_thread(self, keyword: str, api_key: str):
        """
        Thread for executing search
        """
        try:
            self.scraper = YouTubeChannelScraper(api_key)
            self.log(f"Starting search for keyword: {keyword}")
            
            channels = self.scraper.search_channels(keyword)
            self.channels_data = []
            
            total = len(channels)
            for i, channel in enumerate(channels):
                progress = (i + 1) / total
                self.progress.set(progress)
                
                email = self.scraper.extract_email_from_description(
                    channel.get('description', '')
                )
                
                channel_data = {
                    'Name': channel['title'],
                    'URL': channel['url'],
                    'Email': email or 'Not found',
                    'Subscribers': channel['subscribers'],
                    'Video Count': channel['video_count']
                }
                
                self.channels_data.append(channel_data)
                self.log(f"Processed: {channel['title']} - Email: {channel_data['Email']}")
            
            self.log(f"Search completed. Channels found: {len(self.channels_data)}")
            self.export_btn.configure(state="normal")
            
        except Exception as e:
            self.log(f"Search error: {str(e)}")

        finally:
            self.search_btn.configure(state="normal")
            self.progress.set(0)
    
    def export_to_csv(self):
        """
        Export results to CSV
        """
        if not self.channels_data:
            self.log("No data to export")
            return
        
        filename = f"youtube_channels_{self.keyword_entry.get()}.csv"

        try:
            df = pd.DataFrame(self.channels_data)
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            
            self.log(f"Data exported to file: {filename}")

        except Exception as e:
            self.log(f"Export error: {str(e)}")

if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")
    
    app = ScraperApp()
    app.mainloop()