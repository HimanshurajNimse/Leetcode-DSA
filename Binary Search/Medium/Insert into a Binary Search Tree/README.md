# Insert into a Binary Search Tree

| Field | Value |
|-------|-------|
| **Platform** | LeetCode |
| **Difficulty** | Medium |
| **Language** | python3 |
| **Solved On** | December 29, 2026 |
| **Link** | [View Problem](https://leetcode.com/problems/insert-into-a-binary-search-tree/) |
| **Runtime** | 3 ms |
| **Memory** | 21.1 MB |

## Approach

Create newnode = TreeNode(target) upfront.

Handle the empty-tree boundary guard: if root is None, return newnode.

Set curr = root and loop while curr is not None:

If target < curr.val, step to curr.left if it exists; otherwise assign curr.left = newnode and break.

Otherwise, step to curr.right if it exists; otherwise assign curr.right = newnode and break.

Return root after attaching the new node.

## Problem Description

<p>You are given the <code>root</code> node of a binary search tree (BST) and a <code>value</code> to insert into the tree. Return <em>the root node of the BST after the insertion</em>. It is <strong>guaranteed</strong> that the new value does not exist in the original BST.</p>

<p><strong>Notice</strong>&nbsp;that there may exist&nbsp;multiple valid ways for the&nbsp;insertion, as long as the tree remains a BST after insertion. You can return <strong>any of them</strong>.</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>
<img alt="" src="https://assets.leetcode.com/uploads/2020/10/05/insertbst.jpg" style="width: 752px; height: 221px;">
<pre><strong>Input:</strong> root = [4,2,7,1,3], val = 5
<strong>Output:</strong> [4,2,7,1,3,5]
<strong>Explanation:</strong> Another accepted tree is:
<img alt="" src="https://assets.leetcode.com/uploads/2020/10/05/bst.jpg" style="width: 352px; height: 301px;">
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> root = [40,20,60,10,30,50,70], val = 25
<strong>Output:</strong> [40,20,60,10,30,50,70,null,null,25]
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre><strong>Input:</strong> root = [4,2,7,1,3,null,null,null,null,null,null], val = 5
<strong>Output:</strong> [4,2,7,1,3,5]
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li>The number of nodes in&nbsp;the tree will be in the range <code>[0,&nbsp;10<sup>4</sup>]</code>.</li>
	<li><code>-10<sup>8</sup> &lt;= Node.val &lt;= 10<sup>8</sup></code></li>
	<li>All the values <code>Node.val</code> are <strong>unique</strong>.</li>
	<li><code>-10<sup>8</sup> &lt;= val &lt;= 10<sup>8</sup></code></li>
	<li>It's <strong>guaranteed</strong> that <code>val</code> does not exist in the original BST.</li>
</ul>


##  Top Community Optimal Approach

<details>
<summary>Click to expand</summary>

**Title**: ✅ Well Detailed Explanation [Java , C++, Python] 🧠 Beats around 100% users.
**Author**: [@trishitchar](https://leetcode.com/trishitchar/)
**Upvotes**: 38 👍
**Link**: [View Original Post](https://leetcode.com/problems/insert-into-a-binary-search-tree/solutions/3801194/)

---

![image.png](https://assets.leetcode.com/users/images/64ae1a92-cc6e-4766-9cc6-60d110e57010_1690034598.3542624.png)

# \u2705 \u2B06\uFE0F  Approach 1 - iterative method \u2B06 \u267B\uFE0F

In **CPP** or **JAVA** or **PYTHON**, the main difference is nothing. Only have to change 1-2 **word** in **syntax**. Otherwise the whole code and concept will remain same.
 
```
Well defined and describeed in code. Please upvote if it helped.
```

# Complexity
- Time complexity : O(logn)

- Space complexity : O(logn)

# Code
```
     if (root == NULL)
        return new TreeNode(val);
    
    // Create a temporary pointer \'temp\' to store the original root node.
    TreeNode* temp = root;
    
    // Start a while loop to find the appropriate position to insert the new value.
    while (root) {
        // If the value to insert (val) is greater than or equal to the current node\'s value, move to the right subtree.
        if (root->val <= val) {
            // If the right child exists, move \'root\' to the right child and continue the loop.
            if (root->right != NULL)
                root = root->right;
            // If the right child is NULL, it means we have found the appropriate place to insert the new value.
            // Create a new node with the given value and set it as the right child of the current node.
            else {
                root->right = new TreeNode(val);
                // Break out of the loop as the insertion is complete.
                break;
            }
        }
        // If the value to insert (val) is less than the current node\'s value, move to the left subtree.
        else {
            // If the left child exists, move \'root\' to the left child and continue the loop.
            if (root->left != NULL)
                root = root->left;
            // If the left child is NULL, it means we have found the appropriate place to insert the new value.
            // Create a new node with the given value and set it as the left child of the current node.
            else {
                root->left = new TreeNode(val);
                // Break out of the loop as the insertion is complete.
                break;
            }
        }
    }
    
    // Return the original root (temp) of the modified tree after the insertion.
    return temp;
    }
};


```

# \u2705 \u2B06\uFE0F  Approach 1 - recursive method \u2B06 \u267B\uFE0F 

```
Well defined and describeed in code. Please upvote if it helped.
```

# Complexity
- Time complexity : O(logn)

- Space complexity : O(logn)

# Code
```
// If the tree is empty, create a new node with the given value and return it as the new root.
        if(root == NULL) return new TreeNode(val);

        // Compare the value to insert (val) with the current node\'s value.
        if (val > root->val)
            // If the value to insert is greater than the current node\'s value, recursively insert it into the right subtree.
            root->right = insertIntoBST(root->right, val);
        else
            // If the value to insert is less than or equal to the current node\'s value, recursively insert it into the left subtree.
            root->left = insertIntoBST(root->left, val);

        // Return the root of the modified tree after the insertion.
        return root;
```

</details>
