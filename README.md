**Test Case ID:** TC-001  
**Title:** User Registration + Login + Account Deletion (E2E Flow)  
**Priority:** High  
**Module:** Signup / Login / Account Management  
**Type:** End-to-End (E2E)  

**Preconditions:**
- Browser is installed and working
- User is on the website "http://automationexercise.com"
- Test user data is prepared (name, email, password, address, etc.)

---

**Test Steps:**

1. Launch the browser  
2. Navigate to URL: `http://automationexercise.com`  
3. Verify that the home page is visible successfully  
4. Click on the **"Signup / Login"** button  
5. Verify that **"New User Signup!"** is visible  
6. Enter **Name** and **Email Address**  
7. Click the **"Signup"** button  
8. Verify that **"ENTER ACCOUNT INFORMATION"** is visible  
9. Fill in account details:  
   - Title  
   - Name  
   - Email  
   - Password  
   - Date of Birth  
10. Select checkbox **"Sign up for our newsletter!"**  
11. Select checkbox **"Receive special offers from our partners!"**  
12. Fill additional details:  
   - First Name  
   - Last Name  
   - Company  
   - Address  
   - Address 2  
   - Country  
   - State  
   - City  
   - Zipcode  
   - Mobile Number  
13. Click the **"Create Account"** button  
14. Verify that **"ACCOUNT CREATED!"** is visible  
15. Click the **"Continue"** button  
16. Verify that **"Logged in as <username>"** is visible  
17. Click the **"Delete Account"** button  
18. Verify that **"ACCOUNT DELETED!"** is visible  
19. Click the **"Continue"** button  

---

**Expected Result:**  
- The user account should be created successfully  
- The user should be logged in automatically  
- The account should be deleted successfully  
- All confirmation messages should appear as expected  

---

**Postconditions:**  
- The created test user account is removed from the system  
