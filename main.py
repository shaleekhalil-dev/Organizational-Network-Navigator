import os
def setup():
    for d in ['data', 'outputs', 'figures']: os.makedirs(d, exist_ok=True)
    print("ONA Environment Ready.")
if __name__ == "__main__": setup()