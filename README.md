Resource Allocation Graph (RAG) Visualizer

📌 Project Overview

This project is a Resource Allocation Graph (RAG) Visualizer developed using Python.
It helps visualize process-resource relationships in Operating Systems and detects possible deadlocks using graph cycle detection.

The application provides a simple GUI where users can:

Add request edges
Add allocation edges
Visualize the graph
Detect deadlocks

This project is useful for understanding the Deadlock concept in Operating Systems.


🛠️ Technologies & Libraries Used
Programming Language
Python
Libraries
Tkinter
NetworkX
Matplotlib

Install required libraries using:

pip install networkx matplotlib

(Tkinter comes pre-installed with Python in most systems.)


📂 Project Features
✅ Add Request Edge

Represents:

Process → Resource

Example:

P1 → R1

This means the process is requesting a resource.

✅ Add Allocation Edge

Represents:

Resource → Process

Example:

R1 → P1

This means the resource is allocated to a process.

✅ Graph Visualization

The project visualizes the Resource Allocation Graph using:

Blue edges → Request edges
Green edges → Allocation edges
✅ Deadlock Detection

The application checks for cycles in the graph using:

networkx.simple_cycles()

If a cycle exists:

Deadlock warning is displayed

Otherwise:

"No circular wait detected"

📊 Concepts Covered
Operating System Deadlocks
Resource Allocation Graphs
Circular Wait Condition
Graph Theory
Cycle Detection Algorithms

🚀 How to Run the Project
1️⃣ Clone the Repository
git clone https://github.com/your-username/your-repository-name.git
2️⃣ Open the Project Folder
cd your-repository-name
3️⃣ Install Required Libraries
pip install networkx matplotlib
4️⃣ Run the Python File
python osprojectyyy.py
🖥️ GUI Overview

The interface contains:

Process input field
Resource input field
Add Request Edge button
Add Allocation Edge button
Show Graph button
Detect Deadlock button

📈 Example Workflow
Step 1

Enter:

Process = P1
Resource = R1
Step 2

Add Request Edge:

P1 → R1
Step 3

Add Allocation Edge:

R1 → P2
Step 4

Visualize the graph and detect deadlock.


🔍 Deadlock Detection Logic

The project uses cycle detection because:

A cycle in the Resource Allocation Graph may indicate a deadlock.
Circular waiting among processes and resources is one of the necessary conditions for deadlock.

📚 Learning Outcomes

Through this project, I learned:

Operating System Deadlock Concepts
Resource Allocation Graphs
GUI Development using Tkinter
Graph Visualization using NetworkX
Deadlock Detection Techniques
Python Event Handling

🔮 Future Improvements
Add multiple resource instances
Improve GUI design
Add automatic graph updates
Export graph as image
Implement Banker’s Algorithm
Add process/resource deletion feature

👨‍💻 Author

Aditya

⭐ If You Like This Project

Give this repository a ⭐ on GitHub!
