
<?xml version="1.0" encoding="UTF-8"?>

<xsl:stylesheet version="1.0"
xmlns:xsl="http://www.w3.org/1999/XSL/Transform">

<xsl:template match="/">
<html>
<head>
    <title>Student Registration Form</title>
    <link rel="stylesheet" href="style.css"/>
</head>

<body>

    <div class="container">

        <h1>Student Registration Form</h1>

        <h2>Student Details</h2>

        <p>Name: <xsl:value-of select="students/student/name"/></p>
        <p>Branch: <xsl:value-of select="students/student/branch"/></p>
        <p>Semester: <xsl:value-of select="students/student/semester"/></p>

        <form>
            <label>Enter Name:</label>
            <input type="text" placeholder="Enter your name"/>

            <label>Enter Email:</label>
            <input type="email" placeholder="Enter your email"/>

            <label>Select Branch:</label>
            <select>
                <option>CSE</option>
                <option>IT</option>
                <option>EC</option>
                <option>ME</option>
            </select>

            <label>Select Semester:</label>
            <select>
                <option>1st</option>
                <option>2nd</option>
                <option>3rd</option>
                <option>4th</option>
                <option>5th</option>
                <option>6th</option>
                <option>7th</option>
                <option>8th</option>
            </select>

            <button type="button">Submit</button>
        </form>

    </div>

</body>
</html>
</xsl:template>

</xsl:stylesheet>
