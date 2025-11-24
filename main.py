from reflection_utils import *

while True:
    display_menu()
    user_choice = get_input()

    if user_choice == 1:
        reflection_text = input("\nEnter your reflection:\n")
        save_reflection("reflection.txt", reflection_text)

    elif user_choice == 2:
        reflections = read_reflection("reflection.txt")
        if len(reflections) == 0:
            print("\nNo reflections found yet. Try adding one!\n")
        else:
            for reflection in reflections:
                print(f"{reflection}")

    elif user_choice == 3:
        keyword = input("Enter your keyword: ")
        reflections = read_reflection("reflection.txt")
        if len(reflections) == 0:
            print("\nNo reflections found yet. Try adding one!\n")
        else:
            matched_reflection = search_reflection(keyword, reflections)
            if len(matched_reflection) == 0:
                print("\nno matches found\n")
            else:
                for reflection in matched_reflection:
                    print(f"{reflection}")

