import json
from pathlib import Path
from experiment import Experiment

lab_folder = Path(__file__).resolve().parent
json_path = lab_folder / "data" / "experiments.json"
report_path = lab_folder / "reports" / "experiment_summary.txt"

def add_experiment(experiments, experiment_id, model_name, dataset_name, accuracy):
    accuracy=float(accuracy)
    experiment=Experiment(experiment_id,model_name,dataset_name,accuracy)
    
    experiments.append(experiment)

def display_experiments(experiments):
    """Display all experiments clearly."""
    if not experiments:
        print("No experiments are available.")
        return

    for experiment in experiments:
        print(
            f"{experiment.experiment_id} | {experiment.model_name} | {experiment.dataset_name} | Accuracy: {experiment.accuracy:.2f}"
        )
        
def search_experiment(experiments, experiment_id):
    """Return an experiments with the given id"""
    for experiment in experiments:
        if experiment.experiment_id==experiment_id:
            return experiment
    return None

def find_best_experiment(experiments):
    if not experiments:
        return None 
    return max(experiments, key=lambda experiment: experiment.accuracy)   

def save_experiments(experiments,file_path):
    json_path=Path(file_path)

    json_path.parent.mkdir(parents=True, exist_ok=True)
    experiment_records=[experiment.to_dictionary() for experiment in experiments]
    
    for experiment in experiments:
        experiment_records.append(experiment.to_dictionary())
    
    with json_path.open("w", encoding="utf-8") as file:
        json.dump(experiment_records,file,indent=4)

def load_experiment(file_path):
    json_path=Path(file_path)
    
    if not json_path.exists():
        return []
    
    with json_path.open("r",encoding="utf-8") as file:
        return json.load(file)

def write_summary(experiments, file_path):
    report_path=Path(file_path)
    report_path.parent.mkdir(parent=True,exist_ok=True)
    
    
    