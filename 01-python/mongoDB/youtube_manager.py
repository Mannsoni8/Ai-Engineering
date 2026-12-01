
from pymongo import MongoClient
from bson.objectid import ObjectId

client = MongoClient("mongodb://localhost:27017/")

db = client["py-ytmanager"]
video_collection = db["videos"]


def list_all_videos():
    videos = list(video_collection.find())

    if not videos:
        print("No video found.")
        return
    
    print("\n" + "-" * 50)

    for video in videos:
        print(
            f"ID: {video['_id']}, "
            f"Name: {video['name']} "
            f"and Time: {video['time']}"
        )
    print("-" * 50)
    
def add_video(name, time):
    video_collection.insert_one({
        "name": name,
        "time": time
    })
    print("Video added successfully.")


def update_video(video_id, newname, newtime):
    try:
        result = video_collection.update_one(
            {'_id': ObjectId(video_id)},
            {
                "$set": {
                    "name": newname,
                    "time": newtime
                }
            }
        )

        if result.matched_count:
            print("Video updated successfully.")
        else:
            print("Video not found.")

    except Exception:
        print("Invalid video ID.")


def delete_video(video_id):
    try:
        result = video_collection.delete_one(
            {'_id': ObjectId(video_id)}
        )

        if result.deleted_count:
            print("Video deleted successfully.")
        else:
            print("Video not found.")

    except Exception:
        print("Invalid video ID.")


def delete_all_videos():
    confirm = input("Are you sure you want to delete all videos? (yes/no): ")

    if confirm.lower() == "yes":
        result = video_collection.delete_many({})
        print(f"{result.deleted_count} videos deleted successfully.")
    else:
        print("Delete operation cancelled.")


def main():
    while True:
        print("\nYouTube Manager App with DB")
        print("1. List all videos.")
        print("2. Add YouTube video.")
        print("3. Update YouTube video.")
        print("4. Delete a YouTube video.")
        print("5. Delete all videos.")
        print("6. Exit the app.")

        choice = input("Enter your choice: ")

        if choice == "1":
            list_all_videos()

        elif choice == "2":
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            add_video(name, time)

        elif choice == "3":
            video_id = input("Enter video ID to update: ")
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            update_video(video_id, name, time)

        elif choice == "4":
            video_id = input("Enter video ID to delete: ")
            delete_video(video_id)

        elif choice == "5":
            delete_all_videos()

        elif choice == "6":
            print("Exiting the application.")
            break

        else:
            print("Invalid Choice")


if __name__ == "__main__":
    main()
