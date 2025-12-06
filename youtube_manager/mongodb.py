from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb+srv://youtubepy:youtubepy@rohit.lfzupfw.mongodb.net/",tlsAllowInvalidCertificates = True)
    #Not a Good idea to include id and password in code files

db = client["ytmanager"]
video_collection = db["videos"]

print(video_collection)

def list_videos():
    for video in video_collection.find():
        name = video.get("name") or video.get("Name", "N/A")
        time = video.get("time") or video.get("Time", "N/A")
        print(f"ID: {video['_id']}, Name: {name}, Time: {time}")


def add_videos(name,time):
        video_collection.insert_one({"name":name, "time":time})

def update_videos(video_id,new_name,new_time):
        video_collection.update_one({'_id':ObjectId(video_id)},{"$set":{"name":new_name,"time":new_time}})
        
def delete_videos(video_id):
        video_collection.delete_one({"_id":ObjectId(video_id)})

def main():
        while True:
            print("\n Youtube Manager App")
            print("1. List all Youtube Videos")
            print("2. Add Youtube Videos")
            print("3. Update Youtube Videos")
            print("4. Delete Youtube Videos")
            print("5. Exit App")
            choice = input("Enter Your Choice = ")

            if choice == '1':
                list_videos()
            
            elif choice == '2':
                name = input("Enter Name of Video = ")
                time = input("Enter Time of Video = ")
                add_videos(name,time)

            elif choice == '3':
                video_id = input("Enter Video Id to Update = ")
                name = input("Enter Updated Name of Video = ")
                time = input("Enter UpdatedTime of Video = ")
                update_videos(video_id,name,time)

            elif choice == '4':
                video_id = input("Enter Video Id to Delete = ")
                delete_videos(video_id)
            
            elif choice == '5':
                break

            else:
                print("Choose Valid Number")



if __name__ == "__main__":
        main()