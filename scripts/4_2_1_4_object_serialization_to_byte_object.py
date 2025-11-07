import pickle


a_list = ["a", 123, [10, 100, 1000]]
byte_object = pickle.dumps(a_list)
print("Intermediate object type, used to preserve data:", type(byte_object))

# now pass 'bytes' to appropriate driver

# therefore when you receive a bytes object from an appropriate driver you can deserialize it
b_list = pickle.loads(byte_object)
print("A type of deserialized object:", type(b_list))
print("Contents:", b_list)
