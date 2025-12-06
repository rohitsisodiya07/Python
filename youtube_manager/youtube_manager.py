import json

def load_data():
    try:
        with open('youtube.txt','r') as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_data_helper(videos):
    with open('youtube.txt','w') as file:
        json.dump(videos,file)


def  list_all_videos(videos):
    print("\n")
    print("*" * 70)
    for index, video in enumerate(videos,start=1):
        print(f"{index}. {video['name']}, Duration : {video['time']}")

def  add_video(videos):
    name = input("Enter Video Name = ")
    time = input("Enter Video Duration = ")
    videos.append({'name' : name, 'time' : time})
    save_data_helper(videos)

def  update_video(videos):
    list_all_videos(videos)
    updateIndex = int(input("Enter the index Number to Update = "))
    if 1<= updateIndex <=len(videos):
        name = input("Enter New Video Name = ")
        time = input("Enter New Video Duration = ")
        videos[updateIndex - 1] = {'name' : name, 'time' : time}
        save_data_helper(videos)
    else:
        print("Invalid Index Number")

def  delete_video(videos):
    list_all_videos(videos)
    deleteIndex = int(input("Enter the Index Number to be Delete : "))
    if 1<= deleteIndex <=len(videos):
        del videos[deleteIndex - 1]
    else:
        print("Invalid Index Number")

def main():
    videos = load_data()
    while True:
        print("\n YouTube Manager || Choose an Option")
        print("1. List all Youtube Videos")
        print("2. Add a Youtube Video")
        print("3. Update a Youtube Video Detail")
        print("4. Delete a Youtube Video")
        print("5. Exit the App")
        choice = input("Enter Your Choice = ")

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case _:
                print("Invalid Choice")
            
if __name__ == "__main__":
    main()