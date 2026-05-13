from analytics import FileManager
from analytics import DataLoader
from analytics import ResultSaver
from analytics import Report

from analytics.analyser import TopStudentsAnalyser
file_name = "global_university_students_performance_habits_10000.csv"

fm = FileManager(file_name)
fm.check_file()
fm.create_output_folder()

dl = DataLoader(file_name)
dl.load()
dl.preview()

analyser = TopStudentsAnalyser(dl.students)
print(analyser)
analyser.analyse()
analyser.print_results()

saver = ResultSaver(analyser.result, "output/result.json")
report = Report(analyser, saver)
report.generate()