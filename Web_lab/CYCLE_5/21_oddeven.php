<html>
<head>
<title>Odd or even</title>
</head>
<body>
<form method="post">
Enter a number:<input type="text" name="num">
<input type="submit" name="submit" value="check">
</form>

<?php
if(isset($_POST['submit'])){
$num=$_POST['num'];
if($num%2==0)
{
echo "$num is even number";
}
else
{
echo "$num is odd number";
}}
?>
</body>
</html>
