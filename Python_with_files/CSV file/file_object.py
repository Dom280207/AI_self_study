#link video: https://www.youtube.com/watch?v=Uh2ebFW8OYM&t=25s
# this file just contains code. Some basic theory will be written in my notebook
with open("Python_with_files/Newbie280207 - Python.png", "rb") as rf:
    # for line in f:
    #     print(line, end = "")
    # file_content = f.readlines()
    # print(file_content[2])
    # file_content = f.read(10)
    # print(file_content)
    # size_to_read = 10
    # rf_chunk = f.read(size_to_read)
    # while len(rf_chunk) > 0:
    #     print(rf_chunk, end = "")
    #     rf_chunk = f.read(size_to_read)
    # f.seek(5)
    # file_content = f.read(10)
    # print(file_content)
    # print(f.tell())
    # f.seek(0,2)
    # f.write("\nI am a good boy")
    with open("Python_with_files/image_copy.png", "wb") as wf:
        size_to_read = 4096
        rf_chunk = rf.read(size_to_read)
        while (len(rf_chunk) > 0):
            wf.write(rf_chunk)
            rf_chunk = rf.read(size_to_read)