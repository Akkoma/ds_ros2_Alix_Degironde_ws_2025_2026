# ds_ros2_Alix_Degironde_ws_2025_2026

Nom du package :
Nom du nœud	:
Fonctions réalisée par le nœud
Capture montrant le comportement du nœud :
Rqt_graph montrant le comportement du nœud :

## Evaluation pratique
1. Préparation de l'environnement    (3,5pts)
### 1.1. [Question] En quelques mots, qu’est ce que ROS ? Pourquoi et dans quel cas l’utiliser ?
ROS est un middleware qui permet de faire le lien entre un script python ou c++ et un ou des robots, capteurs...

### 1.2. [Question] Quelles sont les différences majeures entre ROS1 et ROS2 ?

ROS2 se connectent via les différents réseaux tels que le WIFI

### 1.3. [Question] Pourquoi faut-il lancer la commande « source install/setup.bash » lors de la création d’un package ? Que permet cette opération et en quoi est-elle nécessaire ? Que contiennent les dossiers build, log et src ?

Cela permet de sourcer les fichiers à executer lors de l'éxecution des noeuds. Sans cela, l'ordinateur ne connait pas les liens des fichiers à executer. Le fichier log contient les logs du builds, src les fichier sources et le dossier build

### 1.4. [Question] Expliquez le fonctionnement d’un topic ROS ? Donnez un exemple d’application. Faites de même pour les service ROS ainsi que pour les Actions. 

Un topic est un sujet ou des noeuds peuvent envoyer des informations et ou d'autres peuvent s'abonner a ce topic pour recevoir c'est message. Ce n'est pas n'importe qu'elle message, chaque topic à un type et n'accepet en envoie uniquement ce type. Exemple `/cmd_vel`qui recoit les instructions de déplacement et le transmet au robot.

### 1.5. [Production] Créer un workspace ros de développement qui respectera le format suivant ds_ros2_<prenom>.<nom>_ws_2025_2026. (Ecrire dans le rapport la commande utilisée.)			   

```
alix.degironde@tpi102-00:~/Public$ mkdir ds_ros2_Alix_Degironde_ws_2025_2026
alix.degironde@tpi102-00:~/Public$ mkdir ds_ros2_Alix_Degironde_ws_2025_2026/src
alix.degironde@tpi102-00:~/Public$ cd ds_ros2_Alix_Degironde_ws_2025_2026/src/
```

En utilisant les commandes mkdir, on crée le workspace avec le nom voulu

 
### 1.6. [Production] Donner la liste des topics disponibles	

En utilisant la commande ros `ros2 topic list` on obtient la liste des topics disponibles, qui est la suivante:

/parameter_events
/rosout
/turtle1/cmd_vel
/turtle1/color_sensor
/turtle1/pose

![topic disponible](/image/topic_turtle_sim.png)

### 1.7. [Production] Donner le type de message du topic permettant de donner la pose de la tortue du simulateur ( nom du type et ensemble des champs)          

En utilisant la commande ros `ros2 topic info /turtle1/pose` on obtient le type de message du topic permettant de donner la pose ainsi que qui est abonné

```bash
alix.degironde@tpi102-00:~/Public/ds_ros2_Alix_Degironde_ws_2025_2026$ ros2 topic info /turtle1/pose
Type: turtlesim/msg/Pose
Publisher count: 1
Subscription count: 0

```

![info disponible](/image/type_topic_pose.png)

### 1.8. [Production] A l'aide du noeud turtle_teleop_key et en affichant les topics adéquats déterminer les bornes de l'environnement de développement (min_x, max_x, min_y, max_y)

En utilisant le noeuds turtle_teleop_key on peut faire déplacer la tortue, grâce a cela on peut la faire bouger bornes de l'environnement. Grâce à `ros2 topic echo /turtle1/pose` on peut écouter la position de la tortue et connaître les bornes


|borne | coordonnées          | image |
| :--------------- |:---------------:| -----:|
| coin bas droit  | x: 11.088889122009277 y: 0.0 |![bas droit](/image/border_b_d.png)|
| coin bas gauche  | x: 0.0 y: 0.0 |![bas gauche](/image/border_b_g.png)|
| coin haut droit   | x: 11.088889122009277 y: 11.088889122009277 |![haut droit](/image/border_h_d.png)|
| coin haut gauche  | x: 0.0 y: 11.088889122009277 |![haut gauche](/image/border_h_g.png)|

### 2.1 Subscribe to pose

Nom du package : distance_mng
Nom du nœud	: distance_mng_pose_node_v0.py
Fonctions réalisée par le nœud : Affichage de la position de la tortue
Capture montrant le comportement du nœud : 
![comportement noeud](/image/distance_mng_pose_node_v0.png)

Rqt_graph montrant le comportement du nœud :
![rqt noeud](/image/distance_mng_pose_node_v0_rqt.png)

### 2.2 Publication de la distance min aux bords

Nom du package : distance_mng
Nom du nœud	: distance_mng_node
Fonctions réalisée par le nœud: recupère la position de la tortue, calcul la distance par rapport aux bords et publie ces distances sur `/distance_minimale`
Capture montrant le comportement du nœud :
![comportement noeud](/image/distance_mng.png)

terminal en bas a gauche ecoute de `/distance_minimale`

Rqt_graph montrant le comportement du nœud :
![rqt noeud](/image/rqt_distance_min.png)


### 3.2 Configuration du nœud (service)

Nom du package :distance_mng
Nom du nœud	: collision_mng_service
Fonctions réalisée par le nœud: Fonction de collision:

- Création du service config respawn permettant de modifier la position de respawn et le seuil pour respawn
- Client du service `turtle1/teleport_absolute` il envoie les coordonées pour respawn en cas d'une distance trop faible par rapport à un bord
- Abonnées à `/distance_minimale` il décide via les informations 
qu'il reçoit de ce topic si oui on non il faut respawn la tortue.

Capture montrant le comportement du nœud :
![comportement noeud](/image/collision_return.png)

Rqt_graph montrant le comportement du nœud :
![rqt noeud](/image/rqt_collision.png)

### 4. Lancement de plusieurs nœud

Nom du package : simturtle_interaction.launch pour 
- distance_mng
- turtlesim

Nom du nœud	:
- turtlesim_node
- collision_mng_service
- distance_mng_node

Fonctions réalisée par le nœud: 
fichier permettant le lancement des noeuds en même temps.
Les 3 noeuds permettent de créer une fenetre turtle sim avec une tortue, et les deux autres noeuds permettent de gérer la position de la tortue est de la faire respawn à des coordonnées quand elle s'approche trop près du bord

Capture montrant le comportement du nœud :
![comportement noeud](/image/launch_file.png)

Rqt_graph montrant le comportement du nœud :
![rqt noeud](/image/launch_file_rqt.png)

### 5. Safe Controller

Nom du package : distance_mng
Nom du nœud	: safe_controller
Fonctions réalisée par le nœud:
fais en sorte que la vitesse diminue lors de l'approche d'un bord, la distance au bord est recuperé via le topic `/distance_minimale`
Capture montrant le comportement du nœud :
Rqt_graph montrant le comportement du nœud :

tache non finit

### 6. Serveur d’action

Nom du package : distance_mng
Nom du nœud	: long_nav_task.py
Fonctions réalisée par le nœud: réalise l'action longue de faire un carré
Capture montrant le comportement du nœud :
Rqt_graph montrant le comportement du nœud :

tache non finit