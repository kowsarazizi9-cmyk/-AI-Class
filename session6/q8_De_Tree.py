import pandas as pd
import json
from itertools import product
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.model_selection import train_test_split as tts
from sklearn.metrics import accuracy_score, ConfusionMatrixDisplay
from sklearn.metrics import confusion_matrix
import matplotlib.pyplot as plt

data = []
grades = [5, 8, 10, 12, 14, 16, 18, 20]
for math, biology, chemistry, physics in product(grades, repeat=4):
    average = (math + biology + chemistry + physics) / 4

    if average < 10:
        approved = 2

    elif biology + chemistry >= math + physics:
        approved = 1
    else:
        approved = 0
        
    data.append({
        "Math": math,
        "Biology": biology,
        "Chemistry": chemistry,
        "Physics": physics,
        "Average": average,
        "Approved": approved
    })
with open("Data.json", "w") as file:
    json.dump(data, file)

with open("Data.json", "r") as file:
    data = json.load(file)
    
data_set = pd.DataFrame(data)

X = data_set[["Math", "Biology", "Chemistry", "Physics", "Average"]]
y = data_set["Approved"]

X_train, X_test, y_train, y_test = tts(
    X, y, test_size=0.20, random_state=42, stratify=y
)

model = DecisionTreeClassifier(max_depth=7,random_state=42)
model = model.fit(X_train, y_train)
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print("Accuracy:", accuracy)

matrix = confusion_matrix(y_test, y_pred, labels=[0, 1, 2])
print("Confusion Matrix:")
print(matrix)

disp = ConfusionMatrixDisplay(
    confusion_matrix=matrix,
    display_labels=["Engineering", "Medical", "Rejected"]
)

disp.plot(cmap="green")
plt.title("Confusion Matrix")
plt.show()

plt.figure(figsize=(24, 12))
plot_tree(
    model,
    feature_names=[
        "Math",
        "Biology",
        "Chemistry",
        "Physics",
        "Average"
    ],
    class_names=[
        "Engineering",
        "Medical",
        "Rejected"
    ],
    filled=True,
    rounded=True,
    fontsize=11,
    max_depth=3
)
plt.title("Student Academic Path Decision Tree")
plt.savefig(
    "Decision_Tree.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()

new_student = pd.DataFrame(
    [[18, 12, 13, 19, 15.5]],
    columns=[
        "Math",
        "Biology",
        "Chemistry",
        "Physics",
        "Average"
    ]
)
result = model.predict(new_student)
if result[0] == 0:
    print("Result: Engineering")

elif result[0] == 1:
    print("Result: Medical")

else:
    print("Result: Rejected")
