import sqlite3

conn = sqlite3.connect('youtube_videos.db')

cursor = conn.cursor()

cursor.execute('''
        CREATE TABLE IF NOT EXISTS videos(
               id INTEGER PRIMARY KEY,
               name TEXT NOT NULL,
               time TEXT NOT NULL)
''')

def  list_videos():
     cursor.execute("SELECT * FROM videos")
     for row in cursor.fetchall():
          print(row)

def add_videos(name,time):
     cursor.execute("INSERT INTO videos (name,time) VALUES (?,?)", (name,time))
     conn.commit()

def update_videos(videos_id,new_name,new_time):
     cursor.execute("UPDATE videos SET name = ?, time = ? WHERE id = ?", (new_name,new_time,videos_id) )
     conn.commit()

def delete_videos(video_id):
     cursor.execute("DELETE FROM Videos WHERE ID = ?", (video_id,))
     conn.commit()

def main():
    while True:
            print("\n YouTube Manager || Choose an Option")
            print("1. List all Youtube Videos")
            print("2. Add a Youtube Video")
            print("3. Update a Youtube Video Detail")
            print("4. Delete a Youtube Video")
            print("5. Exit the App")
            choice = input("Enter Your Choice = ")

            if choice == '1':
                 list_videos()

            elif choice == '2':
                 name = input("Enter Your Video Name = ")
                 time = input("Enter Your Video Time = ")
                 add_videos(name,time)

            elif choice == '3':
                 video_id = input("Enter Video Id to Update : ")
                 name = input("Enter Your Video Name = ")
                 time = input("Enter Your Video Time = ")
                 update_videos(video_id,name,time)

            elif choice == '4':
                 video_id = input("Enter Video Id to Delete")
                 delete_videos(video_id)

            elif choice == '5':
                 break
            
            else:
                 print("Invalid Choice!!")

    conn.close()
                 

if( __name__ == "__main__"):
    main()