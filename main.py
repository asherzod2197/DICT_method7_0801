# POPITEM
class MyDict:
    def __init__(self):
        self.data = {}

    def popitem(self):
        if not self.data:
            print("❌ Dictionary bo‘sh")
            return None

        last_key = None
        for key in self.data:
            last_key = key   

        value = self.data[last_key]
        del self.data[last_key]
        return (last_key, value)

d = MyDict()
d.data = {"a": 1, "b": 2, "c": 3}

print(d.popitem())  
print(d.data)       
