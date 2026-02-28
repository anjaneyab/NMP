
<html>
<style>
tr.border_bottom td {
  border-bottom:1pt solid black;
}
</style>
<body>


<title>dostkisan</title>
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta charset="utf-8">


<meta http-equiv="Content-Type" content="text/html;charset=UTF-8">
	

	
<table width="95%">

<tr>
<td colspan="15">
<h3><center>Total Order Details</center></h3></td>
</tr>
 <tr>
          <th>Date</th>
           <th>Item</th>
		
          <th>Price</th>
          <th>Qty</th>
		
		  <th>Total</th>
		 
		 
   
  </tr>

       <?php 
	   //include 'session.php';
	   $lname = $_GET['location'];
$link2= mysqli_connect("148.72.232.169:3306", "anjaneya", "anju@19", "myareas");
 mysqli_set_charset($link2, 'utf8');
if($link2 === false){
	echo"not connected";
die("ERROR: Could not connect. " . mysqli_connect_error());
}
	   
	                          $result=mysqli_query($link2, "SELECT pid,name,qty,pdat, sum(Qty), unit  FROM `cart` WHERE  `status`='order' AND location='$lname'
group by pid ORDER BY unit ASC");
while($row = mysqli_fetch_array($result, MYSQL_ASSOC))  //while( $row = mysql_fetch_assoc( $result ) )
		  {
			  echo"<tr><th><hr></th></tr>";
			  $pdat=$row['pdat'];
			 
	   echo "<tr>";
				  // echo "<td>".'<img src="images/silk.jpg" width="120" height="100" />'."</td>";
				  	  //  echo "<td>".$row['pdat']."</td>";
				    echo "<td>"."<h2>".$row['name']."</h2>". "</td>";
					  echo "<td>"."<h2>".$row['sum(Qty)']."</h2>". "</td>";
					    echo "<td>"."<h2>".$row['unit']."</h2>". "</td>";
					     // echo "<td>"."<h2>".$row['qty']."</h2>". "</td>";
					  echo "</tr>\n";
}
?>
</table>
</body>
</html>