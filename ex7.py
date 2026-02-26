def student_average(notes_list):
    if not notes_list:
        return 0
    return sum(notes_list) / len(notes_list)


note1 = float(input('Digite a primeira nota: '))
note2 = float(input('Digite a segunda nota: '))

notes = [note1, note2]

print(f"A média entre {note1} e {note2} é igual a {student_average(notes):.2f}")
