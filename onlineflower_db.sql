-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Jan 05, 2025 at 07:12 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.0.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `onlineflower_db`
--

-- --------------------------------------------------------

--
-- Table structure for table `flower_tb`
--

CREATE TABLE `flower_tb` (
  `code` int(6) NOT NULL,
  `fname` varchar(100) NOT NULL,
  `category` varchar(30) NOT NULL,
  `mrp` int(10) NOT NULL,
  `price` int(10) NOT NULL,
  `dis` int(3) NOT NULL,
  `details` text NOT NULL,
  `flower` varchar(50) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `flower_tb`
--

INSERT INTO `flower_tb` (`code`, `fname`, `category`, `mrp`, `price`, `dis`, `details`, `flower`) VALUES
(1201, 'Sunflowers in a Vase', 'Birthday', 650, 520, 20, 'Lovely fresh bouquet of ripe sunflowers with green leaves in a glass vase with vater isolated on white background.', 'Sunflower'),
(1202, 'Rose in a Vase', 'Anniversary', 800, 600, 25, 'Set of 20 Rose Flowers Bunches for Vase (24 Cm, Red) ', 'Rose'),
(1203, 'Expression of Pink', 'Christmas', 600, 480, 20, 'Expression of Pink', 'Mixed');

-- --------------------------------------------------------

--
-- Table structure for table `login_tb`
--

CREATE TABLE `login_tb` (
  `loginid` varchar(30) NOT NULL,
  `pwd` varchar(30) NOT NULL,
  `role` varchar(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `login_tb`
--

INSERT INTO `login_tb` (`loginid`, `pwd`, `role`) VALUES
('admin', '000', 'admin');

-- --------------------------------------------------------

--
-- Table structure for table `order_tb`
--

CREATE TABLE `order_tb` (
  `oid` int(6) NOT NULL,
  `ddate` varchar(20) NOT NULL,
  `fcode` varchar(10) NOT NULL,
  `fname` varchar(100) NOT NULL,
  `price` int(5) NOT NULL,
  `qty` int(5) NOT NULL,
  `tprice` bigint(8) NOT NULL,
  `cname` varchar(60) NOT NULL,
  `phone` varchar(20) NOT NULL,
  `occasion` varchar(100) NOT NULL,
  `address` text NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `order_tb`
--

INSERT INTO `order_tb` (`oid`, `ddate`, `fcode`, `fname`, `price`, `qty`, `tprice`, `cname`, `phone`, `occasion`, `address`) VALUES
(101, '30-Dec-2024', '1201', 'Sunflowers in a Vase', 530, 10, 5300, 'Ashish Kumar', '9876543210', 'Birthday', 'Hari Nagar, Raipur'),
(102, '30-Dec-2024', '1201', 'Sunflowers in a Vase', 520, 10, 5200, 'Ashish Kumar', '9876543210', 'Birthday', 'DD Nagar, Raipur'),
(103, '31-Dec-2024', '1203', 'Expression of Pink', 480, 2, 960, 'Harish Sahu', '9876543210', 'Other', 'Plot No-21/F, Ganesh Nagar, Raipur'),
(104, '8-Jan-2024', '1202', 'Rose in a Vase', 600, 2, 1200, 'Ashish Kumar', '9876543211', '--Select Occasion--', '218, Zonal Market, Sector 10,');

--
-- Indexes for dumped tables
--

--
-- Indexes for table `flower_tb`
--
ALTER TABLE `flower_tb`
  ADD PRIMARY KEY (`code`);

--
-- Indexes for table `login_tb`
--
ALTER TABLE `login_tb`
  ADD PRIMARY KEY (`loginid`);

--
-- Indexes for table `order_tb`
--
ALTER TABLE `order_tb`
  ADD PRIMARY KEY (`oid`);
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
