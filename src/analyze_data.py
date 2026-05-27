def read_expec_lines():
    file_path = "data/expec.t"
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return [line.strip() for line in lines]