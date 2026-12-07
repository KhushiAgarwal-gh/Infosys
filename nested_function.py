def outer():
    msg = "hi from outer"
    def inner():
        print(msg)
    inner()
outer()
