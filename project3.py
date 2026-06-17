import webbrowser

songs = {
    "happy": "Happy song",
    "sad": "Someone Like You",
    "relaxed": "Perfect Ed Sheeran",
    "energetic": "Believer Imagine Dragons",
    "romantic": "All of Me"
}

mood = input("Enter your mood: ").lower()

if mood in songs:
    song = songs[mood]
    print("Playing:", song)

    webbrowser.open(
        f"https://www.youtube.com/results?search_query={song}"
    )
else:
    print("Mood not found")