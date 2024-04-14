############ CODE BLOCK 0 ################
# DO NOT CHANGE THIS CELL.
# THESE ARE THE ONLY IMPORTS YOU ARE ALLOWED TO USE:

import numpy as np
import networkx as nx
import matplotlib.pyplot as plt
import copy
from tree import hierarchy_pos

RNG = np.random.default_rng()

############ CODE BLOCK 10 ################
class Node():
    """
    This class creates node objects which can be used to build any kind of Tree 
    that has at most two children and the nodes contain values.

    Attributes:
        :param self.info: The value of the node.
        :type self.info: int
        :param self.left: The left child of this node, defaults to None.
        :type self.left: Node, optional 
        :param self.left: The right child of this node, defaults to None.
        :type self.left: Node, optional 
    """
    def __init__(self, info, left=None, right=None):
        self.info = info
        self.left = left
        self.right = right

    def __repr__(self):
        """
        This returns a representation of a Node object.

        :return: A string representing the Node object.
        :rtype: str
        """
        # Change this to anything you like, such that you can easily print a Node object.
        return super(Node, self).__repr__()

############ CODE BLOCK 20 ################
class BinaryTree():
    """
    This class creates binary tree objects.
    The tree itself is stored recursively. 
    This means that you can only access the root node directly, 
    while other nodes can be accessed through the root node. 
    (Later in this exercise you will implement several of these methods)

    Attributes:
        :param self.root: The root node of the binary tree, defaults to None.
        :type self.root: Node, optional
    """
    def __init__(self, root=None):
        """
        This initializes a binary tree object.
        Note, that this creates by default an empty tree.
        """
        self.root = root

    def add(self, value):
        """    
        Adds a new node to the binary tree, this should be placed randomly at any empty leaf node.
    
        :param value: The value to be added.
        :type value: int
        """
        if self.root is None:
            self.root = Node(value)
        while True:
            node = self.root
            while True:
                if RNG.random() < 0.5:
                    if node.left is None:
                        node.left = Node(value)
                        return
                    node = node.left
                else:
                    if node.right is None:
                        node.right = Node(value)
                        return
                    node = node.right
        

    def show(self, show_compact=False):
        """
        This method shows the tree, where the root node is colored blue, 
        the left nodes are colored green, and the right nodes are colored red.

        :param show_compact: This gives the option to show a compact form of the tree. 
                             This means that if a node has only one child it will be shown below it instead of left or right.
                             This parameter defaults to False
        :type show_compact: boolean, optional
        """
        if self.root is None:
            raise ValueError("This is an empty tree and can not be show.")
            
        # Recursively add all edges and nodes.
        def add_node_edge(G, color_map, parent_graph_node, node):
            # In case of printing a binary tree check if a node exists
            if node.info in G:
                i = 2
                while f"{node.info}_{i}" in G:
                    i += 1
                node_name = f"{node.info}_{i}"
            else:
                node_name = node.info
            G.add_node(node_name)

            # Make root node or edge to parent node
            if parent_graph_node is not None:
                G.add_edge(parent_graph_node, node_name)
            else:
                color_map.append("blue")
            
            if node.left is not None:
                color_map.append("green")
                add_node_edge(G, color_map, node_name, node.left)
            elif node.right is not None and not show_compact:
                G.add_node(f"N{node_name}")
                G.add_edge(node_name, f"N{node_name}")
                
            if node.right is not None:
                color_map.append("red")
                add_node_edge(G, color_map, node_name, node.right)
            elif node.left is not None and not show_compact:
                G.add_node(f"N{node_name}")
                G.add_edge(node_name, f"N{node_name}")
        
        # Make the graph
        G = nx.DiGraph()
        color_map = []
        add_node_edge(G, color_map, None, self.root)
        name_root = self.root.info

        # Generate the node positions
        pos = hierarchy_pos(G, root=self.root.info, leaf_vs_root_factor=1)
        new_pos = {k:v for k,v in pos.items() if str(k)[0] != 'N'}
        k = G.subgraph(new_pos.keys())

        if isinstance(self, BinarySearchTree) or isinstance(self, BinarySearchTreeDouble):
            nx.draw(k, pos=new_pos, node_color=color_map, with_labels=True, node_size=600)
        else:
            nx.draw(k, pos=new_pos, with_labels=True, node_size=600)

        # Set the plot settings
        x, y = zip(*pos.values())
        x_min, x_max = min(x), max(x)
        plt.xlim(1.01*x_min-0.01*x_max, 1.01*x_max-0.01*x_min)
        plt.ylim(min(y)-0.05, max(y)+0.05)
        plt.show()

############ CODE BLOCK 21 ################
    @staticmethod
    def get_highest_subtree_value(subtree):
        """
        Gets the highest value out of a subsection of a binary tree (not a binary search tree!!).
        This should be a recursive method.

        :param subtree: The node of the subtree.
        :type subtree: Node
        :return: The highest value within this subtree.
        :rtype: int
        """
        if subtree is None:
            return -1
        return max(subtree.info, BinaryTree.get_highest_subtree_value(subtree.left), BinaryTree.get_highest_subtree_value(subtree.right))
        
    def get_highest_value(self):
        """
        Gets the highest value out of a binary tree (not a binary search tree!!).
        This function should use the recursive static method `_get_highest_subtree_value`.

        :return: The highest value within this tree.
        :rtype: int
        """
        return BinaryTree.get_highest_subtree_value(self.root)
        
    @staticmethod
    def count_subtree_leafs(subtree):
        """
        Counts the number of leafs in a subsection of a binary tree.
        This should be a recursive method.
    
        :param subtree: The root of the subtree.
        :type subtree: Node
        :return: The number of leafs in the subtree.
        :rtype: int
        """
        if subtree is None:
            return 0
        if subtree.left is None and subtree.right is None:
            return 1
        return BinaryTree.count_subtree_leafs(subtree.left) + BinaryTree.count_subtree_leafs(subtree.right)

    def count_leafs(self):
        """
        Counts the number of leafs in a binary tree.
        This method should use the recursive method `count_subtree_leafs`.
            
        :return: The number of leafs in the tree.
        :rtype: int
        """
        return BinaryTree.count_subtree_leafs(self.root)

    @staticmethod
    def get_subtree_height(subtree):
        """
        Determines the height of a subsection of a binary tree. 
        This should be a recursive method.
    
        :param subtree: The root of the subtree.
        :type subtree: Node
        :return: The height of the subtree.
        :rtype: int
        """
        if subtree is None:
            return -1
        return 1 + max(BinaryTree.get_subtree_height(subtree.left), BinaryTree.get_subtree_height(subtree.right))

    def get_height(self):
        """
        Determines the height of a binary tree.
        This method should use the recursive method `get_subtree_height`.

        :return: The height of the tree.
        :rtype: int
        """
        return BinaryTree.get_subtree_height(self.root)

############ CODE BLOCK 22 ################
    def __repr__(self):
        """
        This returns the representation of a tree. See above, for how this should look like.
        """
        if self.root is None:
            return '[]'
        else:
            stack = [self.root]
            result = []
            while stack:
                node = stack.pop()
                if node is None:
                    result.append('None')
                else:
                    if isinstance(node, int):
                        result.append(repr(node))
                    else:
                        result.append(repr(node.info))
                        stack.append(node.right)
                        stack.append(node.left)
            return '[' + ' -> '.join(result) + ']'

############ CODE BLOCK 40 ################
class BinarySearchTree(BinaryTree):
    """
    This class creates binary tree objects.
    The tree itself is stored recursively. 
    This means that you can only access the root node directly, 
    while other nodes can be accessed through the root node. 
    (Later in this exercise you will implement several of these methods)

    Attributes:
        :param self.root: The root node of the binary tree, defaults to None.
        :type self.root: Node, optional
    """
    def search(self, value):
        """
        Returns a Tuple with the following two items:
         - the parent of the node with a certain value
         - the node with a certain value
        Note that having access to the parent will prove useful in
        other functions, such as adding and removing.
    
        If the tree does not contain the value, return
        the parent of the node where it should have been
        placed, and a None value.
    
        :param value: The value that you are searching.
        :param type: int
        :return: Tuple of the nodes as described above.
        :rtype: Node, Node
        """
        node = self.root
        parent = None
        while node is not None:
            if node.info == value:
                return parent, node
            parent = node
            if node.info > value:
                node = node.left
            else:
                node = node.right
        return parent, Node
    
    def add(self, value):
        """    
        Adds a new node to the binary search tree, respecting the condition that
        for each node, all values in the left sub-tree are smaller than its value,
        and all values in the right subtree are greater than its value.
        Only add the node with the value, if it does not exist yet in the tree.
    
        :param value: The value to be added.
        :type value: int
        """
        parent, node = self.search(value)
        while node is not None:
            if parent is None:
                self.root = Node(value)
            elif parent.info > value:
                parent.left = Node(value)
            else:
                parent.right = Node(value)
            return
        

############ CODE BLOCK 41 ################
    def get_highest_value(self, subtree=None):
        """
        Gets the highest value out of a binary search tree.
        Implement a faster algorithm compared to a general binary tree highest value algorithm given that this is a binary search tree.
        If no arguments are given this method should give the highest value of the whole tree.

        Note, that an empty tree has a negative infinite value as the highest value.
        
        :param subtree: The root of the subtree, defaults to None.
        :type subtree: Node
        :return: The highest value within this (sub)tree.
        :rtype: int
        """
        if subtree is None:
            subtree = self.root
        if subtree is None:
            return -1
        while subtree.right is not None:
            subtree = subtree.right
        return subtree.info

############ CODE BLOCK 42 ################
    def get_lowest_value(self, subtree=None):
        """
        Gets the lowest value out of a binary search tree.
        Implement a faster algorithm compared to a general binary tree lowest value algorithm given that this is a binary search tree.
        If no arguments are given this method should give the lowest value of the whole tree.

        Note, that an empty tree has a positive infinite value as the highest value.

        :param subtree: The root of the subtree, defaults to None.
        :type subtree: Node
        :return: The lowest value within this (sub)tree.
        :rtype: int
        """
        if subtree is None:
            subtree = self.root
        if subtree is None:
            return -1
        while subtree.left is not None:
            subtree = subtree.left
        return subtree.info

    def is_binary_search_tree(self, subtree=None):
        """
        Returns whether the tree is a valid binary search tree. 
        Hint: You can implement this as a recursive method. 
        You can under some assumptions make use of
        get_lowest_value and get_highest_value.
        If no arguments are given this method should check if the whole tree is a valid binary search tree.

        :param subtree: The root of the subtree, defaults to None.
        :type subtree: Node
        :return: true iff it is a valid binary search tree
        :rtype: Boolean
        """
        if subtree is None:
            subtree = self.root
        if subtree is None:
            return True
        lowest = self.get_lowest_value(subtree.left)
        highest = self.get_highest_value(subtree.right)
        if lowest > subtree.info or highest < subtree.info:
            return False
        while subtree.left is not None:
            if not self.is_binary_search_tree(subtree.left):
                return False
            break
        while subtree.right is not None:
            if not self.is_binary_search_tree(subtree.right):
                return False
            break

############ CODE BLOCK 43 ################
    def remove(self, value):
        """
        Removes a node from the binary search tree. 
    
        :param value: The value that needs to be deleted.
        :type value: int
        """
        parent, node = self.search(value)
        if node is None:
            return
        while True:
            if node.left is None and node.right is None:
                if parent is None:
                    self.root = None
                elif parent.left is node:
                    parent.left = None
                else:
                    parent.right = None
                return
            if node.left is None:
                if parent is None:
                    self.root = node.right
                elif parent.left is node:
                    parent.left = node.right
                else:
                    parent.right = node.right
                return
            if node.right is None:
                if parent is None:
                    self.root = node.left
                elif parent.left is node:
                    parent.left = node.left
                else:
                    parent.right = node.left
                return
            parent, min_node = node, node.right
            while min_node.left is not None:
                parent, min_node = min_node, min_node.left
            node.info = min_node.info
            node = min_node

############ CODE BLOCK 50 ################
class NodeD():
    """
    This class creates node objects which can be used to build any kind of Tree 
    that has at most two children and the nodes contain values.

    Attributes:
        :param self.info: The value of the node.
        :type self.info: int
        :param self.parent: The parent of this node, defaults to None.
        :type self.parent: Node, optional 
        :param self.left: The left child of this node, defaults to None.
        :type self.left: Node, optional 
        :param self.left: The right child of this node, defaults to None.
        :type self.left: Node, optional 
    """
    def __init__(self, info, parent=None, left=None, right=None):
        self.info = info
        self.parent = parent
        self.left = left
        self.right = right

    def __repr__(self):
        """
        This returns a representation of a Node object.

        :return: A string representing the Node object.
        :rtype: str
        """
        # Change this to anything you like, such that you can easily print a Node object.
        return super(NodeD, self).__repr__() 

############ CODE BLOCK 60 ################
class BinarySearchTreeDouble(BinaryTree):
    """
    This class creates binary tree objects with double-linked nodes (NodeD).
    The tree itself is stored recursively. 
    This means that you can only access the root node directly, 
    while other nodes can be accessed through the root node. 

    Attributes:
        :param self.root: The root node of the binary tree, defaults to None.
        :type self.root: Node, optional
    """
    def __init__(self, root=None):
        """
        This initializes a binary tree object.
        Note, that this creates an empty tree
        """
        self.root = root
    
    def search(self, value):
        """
        Returns a NodeD with the value that was searched for.
        Note, that NodeD objects already have access to the parent.
        So, it does not need to be returned.
    
        If the tree does not contain the value, return None.
    
        :param value: The value that you are searching.
        :param type: int
        :return: The NodeD with attribute info equal to value
        :rtype: NodeD
        """
        node = self.root
        while node is not None:
            if node.info == value:
                return node
            if node.info > value:
                node = node.left
            else:
                node = node.right
        return None

    def add(self, value):
        """    
        Adds a new node to the binary search tree, respecting the condition that
        for each node, all values in the left sub-tree are smaller than its value,
        and all values in the right subtree are greater than its value.
        Only add the node with the value, if it does not exist yet in the tree.
    
        :param value: The value to be added.
        :type value: int
        """
        if self.root is None:
            self.root = NodeD(value)
        else:
            node = self.root
            while True:
                if node.info == value:
                    return
                if node.info > value:
                    if node.left is None:
                        node.left = NodeD(value, node)
                        return
                    node = node.left
                else:
                    if node.right is None:
                        node.right = NodeD(value, node)
                        return
                    node = node.right


    def remove(self, value):
        """
        Removes a node from the binary search tree. 
    
        :param value: The value that needs to be deleted.
        :type value: int
        """
        node = self.search(value)
        if node is None:
            return
        if node.left is None and node.right is None:
            if node.parent is None:
                self.root = None
            elif node.parent.left is node:
                node.parent.left = None
            else:
                node.parent.right = None
        elif node.left is None:
            if node.parent is None:
                self.root = node.right
            elif node.parent.left is node:
                node.parent.left = node.right
            else:
                node.parent.right = node.right
        elif node.right is None:
            if node.parent is None:
                self.root = node.left
            elif node.parent.left is node:
                node.parent.left = node.left
            else:
                node.parent.right = node.left
        else:
            parent = node
            successor = node.right
            while successor.left is not None:
                parent = successor
                successor = successor.left
            node.info = successor.info
            if parent.left is successor:
                parent.left = successor.right
            else:
                parent.right = successor.right


############ END OF CODE BLOCKS, START SCRIPT BELOW! ################
