
CheckLength = lambda s : len(s) > 5

def main():

    Data = ["qwetert","wqe","oqifrowe"]

    filterData = list(filter(CheckLength,Data))

    print(filterData)


if __name__ == "__main__":
    main()