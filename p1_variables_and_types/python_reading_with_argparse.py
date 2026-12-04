import argparse

# python python_reading_with_argparse.py "Teodor Petkov" 28
parser = argparse.ArgumentParser(description='Program name')
parser.add_argument('name', type=str, help='Your name')
parser.add_argument('age', type=int, help='Your age')

args = parser.parse_args()

print(f'Hello, {args.name}!')

if args.age:
    print(f'{args.name} is {args.age} years old.')
