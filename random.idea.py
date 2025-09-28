import random as rd
from datetime import datetime

print("Welcome to Youtube Channel Idea Generator!")
themes = {
    1: "Tech",
    2: "Cooking",
    3: "Gaming",
    4: "Education"
}
print(themes)

try:
    idea = int(input("Choose about your channel theme:"))
    if idea not in themes:
        raise ValueError("Invalid choice")
    
    if idea == 1:
        print("Great! tech channels are very popular.")
        print("Do you want video ideas for your tech channel?")
        opt = str(input("yes/no:"))
        if opt.lower() == "yes":
            video_idea = rd.choice([
                "Top 10 smartphones in 2025",
                "How to build a gaming PC",
                "How are our smartphones's screens works? ",
                "AI vs Human: The Ultimate Content Showdown",
                "The Great AI Debate: Creators vs. Algorithms",
                "Zero to AI Hero: 30-Day Creator Challenge",
                "The AI Content Ethics Handbook",
                "Hyper-Personalization: AI-Driven Content Strategies",
                "Voice Search Optimization Masterclass 2025",
                "Mastering Genie 2: Build Your Own AI Game World"
            ])
            print("Here is your video idea:", video_idea)

            video_lengths = ["Short (5-10 mins)", "Medium (10-20 mins)", "Long (20-30 mins)"]
            suggested_length = rd.choice(video_lengths)
            print(f"Suggested video length: {suggested_length}")

            thumbnail_ideas = [
                 "Close-up reaction shot",
                 "Bold text with arrow pointing",
                 "Before/After comparison",
                 "Action screenshot with overlay text"]
            
            print(f"Thumbnail suggestion: {rd.choice(thumbnail_ideas)}")
            def save_idea(theme, video_idea):
                with open("my_video_ideas.txt", "a") as f:
                   f.write(f"Theme: {theme}\nIdea: {video_idea}\nDate: { datetime.now().strftime('%Y-%m-%d')}\n\n")
                   print("Idea saved successfully!")
            save_idea(themes[idea], video_idea)
        else:
            print("Okay! thanks for using our services")

    
    if idea == 2:
        print("Great! Cooking channel is Tasty Choice.")
        print("Do you want video ideas for your cooking channel?")
        opt = str(input("yes/no:"))
        if opt.lower() == "yes":
            video_idea = rd.choice([
                "5-Minute Healthy Breakfast Recipes for Busy People",
                "Master the Perfect Pizza Dough: Tips and Tricks",
                "Budget-Friendly Meal Prep for the Whole Week",
                "Traditional Indian Street Food at Home",
                "Ultimate Guide to Baking Sourdough Bread",
                "Quick and Easy One-Pot Meals",
                "Vegetarian Versions of Popular Meat Dishes",
                "Secret Restaurant-Style Pasta Recipes",
                "International Desserts Made Simple",
                "Kid-Friendly Cooking Projects for Weekends"
            ])
            print("Here is your video idea:", video_idea)

            video_lengths = ["Short (5-10 mins)", "Medium (10-20 mins)", "Long (20-30 mins)"]
            suggested_length = rd.choice(video_lengths)
            print(f"Suggested video length: {suggested_length}")

            thumbnail_ideas = [
                 "Close-up reaction shot",
                 "Bold text with arrow pointing",
                 "Before/After comparison",
                 "Action screenshot with overlay text"]
            
            print(f"Thumbnail suggestion: {rd.choice(thumbnail_ideas)}")
            def save_idea(theme, video_idea):
                with open("my_video_ideas.txt", "a") as f:
                   f.write(f"Theme: {theme}\nIdea: {video_idea}\nDate: { datetime.now().strftime('%Y-%m-%d')}\n\n")
                   print("Idea saved successfully!")
            save_idea(themes[idea], video_idea)
        else:
            print("Okay! thanks for using our services")


    if idea == 3:
        print("Great! Gaming channels are very Fun and Etertainment.")
        print("Do you want video ideas for your Gaming channel?")
        opt = str(input("yes/no:"))
        if opt.lower() == "yes":
            video_idea = rd.choice([
                "10 Hidden Easter Eggs in Minecraft 2025 Update",
                "How to Become a Pro at Valorant: Advanced Tips",
                "Building the Ultimate Gaming Setup Under $1000",
                "GTA 6 Secret Locations & Easter Eggs Guide",
                "Fortnite Pro Strategies: Win More Games",
                "Gaming Room Tour & Setup Guide 2025",
                "Top 10 Upcoming Games of 2026",
                "How to Start Streaming on Twitch: Complete Guide",
                "Best Gaming Mods That Change Everything",
                "Speedrunning Tips for Beginners"
            ])
            print("Here is your video idea:", video_idea)

            video_lengths = ["Short (5-10 mins)", "Medium (10-20 mins)", "Long (20-30 mins)"]
            suggested_length = rd.choice(video_lengths)
            print(f"Suggested video length: {suggested_length}")

            thumbnail_ideas = [
                 "Close-up reaction shot",
                 "Bold text with arrow pointing",
                 "Before/After comparison",
                 "Action screenshot with overlay text"]
            
            print(f"Thumbnail suggestion: {rd.choice(thumbnail_ideas)}")
            def save_idea(theme, video_idea):
                with open("my_video_ideas.txt", "a") as f:
                   f.write(f"Theme: {theme}\nIdea: {video_idea}\nDate: { datetime.now().strftime('%Y-%m-%d')}\n\n")
                   print("Idea saved successfully!")
            save_idea(themes[idea], video_idea)
        else:
            print("Okay! thanks for using our services")

    if idea == 4:
        print("Great! Educational channels are very Helpfull.")
        print("Do you want video ideas for your Educational channel?")
        opt = str(input("yes/no:"))
        if opt.lower() == "yes":
            video_idea = rd.choice([
                "Study Tips: How to Learn Anything in Half the Time",
                "Complete Python Programming Course for Beginners",
                "Math Tricks That Your Teachers Never Taught You",
                "How to Write Essays That Get A+ Every Time",
                "Memory Techniques for Better Exam Performance",
                "Science Experiments You Can Do at Home",
                "History Explained: World War 2 in 20 Minutes",
                "Learn Any Language: Proven Methods for Fast Results",
                "Critical Thinking Skills: Master Problem Solving",
                "Financial Literacy 101: Money Management for Students"
            ])
            print("Here is your video idea:", video_idea)

            video_lengths = ["Short (5-10 mins)", "Medium (10-20 mins)", "Long (20-30 mins)"]
            suggested_length = rd.choice(video_lengths)
            print(f"Suggested video length: {suggested_length}")

            thumbnail_ideas = [
                 "Close-up reaction shot",
                 "Bold text with arrow pointing",
                 "Before/After comparison",
                 "Action screenshot with overlay text"]
            
            print(f"Thumbnail suggestion: {rd.choice(thumbnail_ideas)}")
            def save_idea(theme, video_idea):
                with open("my_video_ideas.txt", "a") as f:
                   f.write(f"Theme: {theme}\nIdea: {video_idea}\nDate: { datetime.now().strftime('%Y-%m-%d')}\n\n")
                   print("Idea saved successfully!")
            save_idea(themes[idea], video_idea)
        else:
            print("Okay! thanks for using our services")

except ValueError:
    print("Please enter a valid number between 1-4")


     

