#!/bin/bash

dir=$1

if [ -d "$dir" ]; then
    echo "Directory '$dir' already exists."
else
    mkdir "$dir" || echo "Error creating directory"; exit 1
fi

touch ./"$dir"/input.txt

cat << EOF >> ./"$dir"/main.py
def main():
    with open("input.txt", "r") as f:
        pass


if __name__ == "__main__":
    main()
EOF