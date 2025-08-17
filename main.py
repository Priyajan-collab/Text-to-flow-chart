import torch

def main():
    if torch.cuda.is_available():
        print(f"CUDA device count: {torch.cuda.device_count()}")
        print(f"Current CUDA device: {torch.cuda.current_device()}")
        print(f"Device name: {torch.cuda.get_device_name(0)}") # Assuming device 0
    print("Hello from text-to-flowchart!")


if __name__ == "__main__":
    main()
