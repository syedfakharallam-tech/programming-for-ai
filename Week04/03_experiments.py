from pathlib import Path
import json
class Experiment:
    def __init__(self,experiment_id,model_name,dataset_name,accuracy):
        if accuracy<0 or accuracy>100:
            raise ValueError("Accuracy must be between 0 and 100")
        self.experiment_id=experiment_id
        self.model_name=model_name
        self.dataset_name=dataset_name
        self.accuracy=accuracy

    def to_dictionary(self):
        return {
            "experiment_id":self.experiment_id,
            "model_name":self.model_name,
            "dataset_name":self.dataset_name,
            "accuracy":self.accuracy
        }

def save_experiments(experiments,file_path):
    json_path=Path(file_path)

    json_path.parent.mkdir(parents=True, exist_ok=True)
    experiment_records=[]
    
    for experiment in experiments:
        experiment_records.append(experiment.to_dictionary())
    
    with json_path.open("w", encoding="utf-8") as file:
        json.dump(experiment_records,file,indent=4)
    
def load_experiment(file_path):
    json_path=Path(file_path)
    
    with json_path.open("r",encoding="utf-8") as file:
        return json.load(file)
        

def main():
    lab_folder=Path(__file__).resolve().parent
    json_path= lab_folder/"data"/"experiment.json"
    
    

    experiments=[
        Experiment(101,"Classifier1","dataset 1",0.5),
        Experiment(102,"Classifier2","dataset 2",0.6),
        Experiment(103,"Classifier3","dataset 3",0.7)

    ]
    
    save_experiments(experiments,json_path)
    print(f"Experiments saved at: {json_path}")
    print(f"Experiments saved at: {json_path.resolve()}")
    

    


    

if __name__=="__main__":
    main()