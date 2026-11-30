import sqlite3

conn = sqlite3.connect("youtube_video.db")

cursor = conn.cursor()

cursor.execute("""CREATE TABLE IF NOT EXISTS videos(
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    time TEXT NOT NULL
    )""")


def list_all_videos():
    cursor.execute("SELECT * FROM videos")
    videos = cursor.fetchall()

    if not videos:
        print("No videos available.")
        return

    print("\n" + "-" * 50)

    for row in videos:
        print(f"ID: {row[0]} | Name: {row[1]} | Time: {row[2]}")

    print("-" * 50)


def add_video(name, time):
    cursor.execute("INSERT INTO videos (name,time) VALUES (?, ?)", (name, time))
    conn.commit()
    print("Video added successfully.")


def update_video(video_id, newname, newtime):
    cursor.execute(
        "UPDATE videos SET name = ?, time = ? WHERE id = ?",
        (newname, newtime, video_id),
    )
    if cursor.rowcount > 0:
        print("Video updated successfully.")
    else:
        print("Video not found.")


def delete_video(video_id):
    cursor.execute("DELETE FROM videos WHERE id = ?", (video_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Video deleted successfully.")
    else:
        print("Video not found.")


def delete_all_videos():
    confirm = input("Delete all videos? (yes/no): ")

    if confirm.strip().lower() == "yes":
        cursor.execute("DELETE FROM videos")
        deleted_count = cursor.rowcount
        conn.commit()

        print(f"{deleted_count} videos deleted successfully.")
    else:
        print("Deletion cancelled.")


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
            video_id = input("Enter video ID to delete:")
            delete_video(video_id)

        elif choice == "5":
            print("5. Delete all videos.")
            delete_all_videos()

        elif choice == "6":
            print("Exiting the application.")
            break

        else:
            print("Invalid Choice")

    conn.close()


if __name__ == "__main__":
    main()
