<<<<<<< HEAD
Use Case - Perform Statistics analysis geographically
Primary Actor: User
Goal: Calculate statistics from geographic regions selected on map
Main Success Scenario:

1. User selects this option
2. User selects function to calculate, mean, median, variance, etc
3. System computes values
4. Display map with data overlayed



Use Case - Select Dataset
Primary Actor: User
Goal: Select dataset from system for further analysis
Preconditions: Datasets are loaded by program
Main Success Scenario:

1. User types in dataset to select
2. Dataset exists
3. Dataset is selected



Use Case - Add Dataset
Primary Actor: User
Goal: Add dataset to system
Main Success Scenario:

1. User types in a unique dataset name with a URL
2. URL is valid
3. User specifies aliases for columns and datapoints (city/town, etc)
4. Dataset is added to the system



Use Case - Remove Dataset
Primary Actor: User
Goal: Remove dataset from system
Preconditions: Dataset exists
Main Success Scenario:

1. User types in a dataset name to remove
2. Dataset is removed



Use Case - List Datasets
Primary Actor: User
Goal: Display all datasets in system, as well as selected dataset
Preconditions: Datasets are loaded by program
Main Success Scenario:

1. Display all datasets in system
2. Indicate the selected dataset if any



Use Case - Generate Heatmap
Primary Actor: User
Goal: Generate a heatmap from selected datasets and value ranges
Preconditions: Dataset is selected
Success Scenario:
=======
# Use Cases

## Use Case - Add Database
**Primary Actor:** User  
**Goal:** Add a new database to the system with a URL  
**Preconditions:** CLI is running  
**Success Scenario:**
1. User enters add command with database name and URL.
2. System parses arguments.
3. System validates input (two arguments required).
4. System calls DBM Add.
5. DBM creates new database object.
6. System confirms success to user.

**Diagram:** See `UC_Add.txt`

---

## Use Case - List All Databases
**Primary Actor:** User  
**Goal:** Display all available databases  
**Preconditions:** At least one database exists  
**Success Scenario:**
1. User enters list command.
2. System retrieves all databases from DBM.
3. System loops through and displays each database.
4. Selected databases are marked with asterisk.

**Diagram:** See `UC_List`

---

## Use Case - Select Database
**Primary Actor:** User  
**Goal:** Select one or more databases for analysis  
**Preconditions:** Databases exist in system  
**Success Scenario:**
1. User enters select command with database name(s).
2. System adds database(s) to selected list.
3. Multiple databases can be selected.

**Diagram:** See `UC_Select`

---

## Use Case - Unselect Database
**Primary Actor:** User  
**Goal:** Remove database(s) from selection  
**Preconditions:** At least one database is selected  
**Success Scenario:**
1. User enters unselect command with database name or "all".
2. If "all", system clears entire selection.
3. Otherwise, system removes specific database from selection.

**Diagram:** See `UC_Unselect`

---

## Use Case - Remove Database
**Primary Actor:** User  
**Goal:** Delete a database from the system  
**Preconditions:** Database exists in system  
**Success Scenario:**
1. User enters remove command with database name.
2. System calls DBM Remove.
3. DBM calls database object's remove method.
4. Database is deleted from system.

**Diagram:** See `UC_Rem`

---

## Use Case - Set Geographic Bounds
**Primary Actor:** User  
**Goal:** Define geographic scope for analysis  
**Preconditions:** Heatmap generation is planned  
**Success Scenario:**
1. User enters bounds command with longitude, latitude, and radius.
2. System calls MapFactory bounds method.
3. System stores bounds for subsequent analysis.

**Diagram:** See `UC_Bounds`

---

## Use Case - Generate Heatmap
**Primary Actor:** User  
**Goal:** Generate a heatmap from selected datasets and value ranges  
**Preconditions:** Dataset is loaded and selected  
**Success Scenario:**
1. User selects dataset.
2. User chooses metrics.
3. User defines geographic scope and metric to compare and manipulate.
4. System generates heatmap via MapFactory.
5. Heatmap is displayed using matplotlib.

**Diagram:** See `UC_Gen.txt` and `Seq_Gen.txt` (sequence diagram)

---

## Use Case - Overlay
**Primary Actor:** User  
**Goal:** Overlay two datasets.  
**Preconditions:** UC Generate Heatmap has been completed.  
**Success Scenario:**
1. User selects overlay option.
2. User picks style of overlay.
3. System generates new map.
4. Visualization is displayed.

---

## Use Case - Perform Statistics Analysis Geographically
**Primary Actor:** User  
**Goal:** Calculate statistics from geographic regions selected on map.  
**Success Scenario:**
1. User selects this option.
2. User selects function to calculate (mean, median, variance, etc.).
3. System computes values via MapFactory.get_data().
4. Display map with data overlayed.
>>>>>>> feature/cmd

1. User selects dataset
2. User chooses metrics
3. User defines geographic scope and metric to compare and manipulate
4. System generates heatmap
5. Heatmap is saved as a file
