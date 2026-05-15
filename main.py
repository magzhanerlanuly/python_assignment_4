from analytics import FileManager, DataLoader, ResultSaver, Report, GpaAnalyser
def main():
    fm = FileManager('students.csv')
    fm.create_output_folder()

    dl = DataLoader('students.csv')
    dl.load()

    analysers = [GpaAnalyser(dl.students)]

    print('Running all analysers:')
    for a in analysers:
        print(a)
        a.analyse()
        a.print_results()

    saver = ResultSaver(analysers[0].result, 'output/result.json')
    report = Report(analysers[0], saver)
    report.generate()


if __name__ == "__main__":
    main()
