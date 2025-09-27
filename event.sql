-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Feb 28, 2025 at 07:59 AM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `event`
--

-- --------------------------------------------------------

--
-- Table structure for table `banquethall`
--

CREATE TABLE `banquethall` (
  `BanquetHall_Id` int(11) NOT NULL,
  `EventId` int(11) NOT NULL,
  `BanquetHallName` varchar(30) NOT NULL,
  `BanquetHallLocation` varchar(30) NOT NULL,
  `Capacity` int(11) NOT NULL,
  `Price` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `banquethall`
--

INSERT INTO `banquethall` (`BanquetHall_Id`, `EventId`, `BanquetHallName`, `BanquetHallLocation`, `Capacity`, `Price`) VALUES
(1, 10, 'Radhe', 'Vadaj', 1500, 2500),
(3, 8, 'LemonTree', 'RiverFront', 1500, 1000),
(4, 9, 'DesiTadka', 'Odhav', 800, 550),
(5, 5, 'Mehmannawazi', 'Vastrapur', 2000, 1500),
(6, 9, 'FoodyArena', 'Gandhinagar', 1200, 1000);

-- --------------------------------------------------------

--
-- Table structure for table `booking`
--

CREATE TABLE `booking` (
  `BookingId` int(11) NOT NULL,
  `CustomerId` int(10) NOT NULL,
  `EventId` int(10) NOT NULL,
  `Manager_ID` int(11) NOT NULL,
  `PartyPlot_ID` int(11) NOT NULL,
  `BanquetHall_ID` int(11) NOT NULL,
  `Person` int(11) NOT NULL,
  `Start_Booking_Date` date NOT NULL,
  `End_Booking_Date` date NOT NULL,
  `Total_Days` int(11) NOT NULL,
  `Amount` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `booking`
--

INSERT INTO `booking` (`BookingId`, `CustomerId`, `EventId`, `Manager_ID`, `PartyPlot_ID`, `BanquetHall_ID`, `Person`, `Start_Booking_Date`, `End_Booking_Date`, `Total_Days`, `Amount`) VALUES
(25, 22, 9, 25, 0, 1, 4, '2025-12-23', '2025-12-27', 4, 224),
(26, 22, 9, 25, 4, 0, 125, '2025-12-25', '2025-12-29', 4, 8000),
(27, 21, 8, 22, 3, 0, 48, '2025-12-25', '2026-01-20', 26, 39000),
(28, 22, 5, 25, 7, 0, 250, '2025-01-10', '2025-01-15', 5, 7500),
(29, 22, 8, 25, 0, 1, 1000, '2026-01-15', '2026-01-20', 5, 12500),
(30, 22, 11, 40, 3, 0, 40, '2025-12-21', '2025-12-23', 2, 3000),
(31, 22, 11, 41, 3, 0, 40, '2024-12-15', '2024-12-25', 10, 15000),
(32, 22, 11, 41, 6, 0, 1000, '2024-09-04', '2024-09-10', 6, 12000);

-- --------------------------------------------------------

--
-- Table structure for table `customer`
--

CREATE TABLE `customer` (
  `CustomerId` int(11) NOT NULL,
  `CustomerFirstName` varchar(20) NOT NULL,
  `CustomerLastName` varchar(30) NOT NULL,
  `CustomerPassword` varchar(30) NOT NULL,
  `CustomerEmail` varchar(30) NOT NULL,
  `CustomerPhoneno` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `customer`
--

INSERT INTO `customer` (`CustomerId`, `CustomerFirstName`, `CustomerLastName`, `CustomerPassword`, `CustomerEmail`, `CustomerPhoneno`) VALUES
(10, 'ramesh', 'salesa', 'rhsa', 'rameshsalesa@gmail.com', 9874563210),
(11, 'Mekush', 'Salesa', 'MhSa', 's@gmail.com', 9874563210),
(14, 'dds', 'dgd', 'dsdd', 'sfd@gmail.com', 9874563210),
(17, 'fbf', 'cxfg', 'ffcg', 'SF@gmail.com', 4758961230),
(18, 'meet', 'prajapati', 'mtpi', 'meet@gmail.com', 9874563210),
(19, 'Dhruv', 'Rathod', 'DvRd', 'rathoddhruv@gmail.com', 9104139886),
(21, 'Raj', 'Anikat', 'RjAt', 'raj@gmail.com', 9104139886),
(22, 'Mahi', 'Shah', 'MiSh', 'mahi@gmail.com', 9874563210),
(23, 'ddf', 'gfdf', 'dfgf', 'w@gmail.com', 9874563210);

-- --------------------------------------------------------

--
-- Table structure for table `event`
--

CREATE TABLE `event` (
  `EventId` int(11) NOT NULL,
  `EventName` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `event`
--

INSERT INTO `event` (`EventId`, `EventName`) VALUES
(1, 'Birthday'),
(5, 'BBBIRTH da'),
(6, 'Birthday C'),
(8, 'Ring Cerem'),
(9, 'ffff'),
(11, 'ring'),
(12, 'Birthday');

-- --------------------------------------------------------

--
-- Table structure for table `manager`
--

CREATE TABLE `manager` (
  `Manager_Id` int(20) NOT NULL,
  `ManagerFirstname` varchar(30) NOT NULL,
  `ManagerLastname` varchar(30) NOT NULL,
  `ManagerPassword` varchar(11) NOT NULL,
  `ManagerEmail` varchar(30) NOT NULL,
  `ManagerPhoneno` bigint(20) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `manager`
--

INSERT INTO `manager` (`Manager_Id`, `ManagerFirstname`, `ManagerLastname`, `ManagerPassword`, `ManagerEmail`, `ManagerPhoneno`) VALUES
(20, 'Prajapati', 'Meet', 'PiMt', 'prajapatimeet@gmail.com', 9104139886),
(21, 'Raj', 'Sinha', 'RjSa', 'rajsinha@gmail.com', 9147859663),
(22, 'vs', 'sgs', 'vsss', 'sd@gmail.com', 9104139886),
(23, 'sdasd', 'vsgdsdgs', 'sdvs', 'a@gmail.com', 1425367890),
(24, 'sfs', 'ssd', 'sssd', 'd@gmail.com', 9874563210),
(25, 'Prajapati', 'Meet', 'PiMt', 'prajapatimeet372@gmail.com', 9104139886),
(26, 'gd', 'hfgh', 'gdhh', 'f@gmail.com', 9104139886),
(27, 'bdf', 'dfgdfg', 'bfdg', 'dfgdg@gmail.com', 7894563210),
(28, 'Umesh', 'Shah', 'UhSh', 'umesh@gmail.com', 9104139886),
(29, 'f', 'f', 'ffff', 'e@gmail.com', 9104139886),
(30, 'Rajendra', 'shah', 'Rash', 'rajendra@gmail.com', 9140589776),
(31, 'hj', 'f', 'hjff', 'd@gmail.com', 9147895663),
(32, 'Meet', 'PArasd', 'MtPd', 'g@gmail.com', 9104139886),
(33, 'Rohit', 'Sharmna', 'RtSa', 'rohitsharma@gmail.com', 9147856324),
(34, 'Akash', 'Medatiya', 'AhMa', 'akash@gmail.com', 9748563210),
(35, 'Ramesh', 'Prajapati', 'RhPi', 'ramesh@gmail.com', 9104139886),
(36, 'Virat', 'Kohli', 'VtKi', 'virat@gmail.com', 9471253689),
(37, 'Sunil', 'Shetty', 'SlSy', 'sunil@gmail.com', 9874562130),
(38, 'Rajesh', 'Sharma', 'RhSa', 'rajesh@gmail.com', 9478563210),
(39, 'Shreyas', 'Verma', 'SsVa', 'shreyas@gmail.com', 9874563210),
(40, 'Adarsh', 'Yadav', 'AhYv', 'adarsh@gmail.com', 9104139886),
(41, 'Meet', 'Prajapati', 'MtPi', 'meet@gmail.com', 9874563210);

-- --------------------------------------------------------

--
-- Table structure for table `partyplot`
--

CREATE TABLE `partyplot` (
  `PartyPlot_Id` int(11) NOT NULL,
  `EventId` int(11) NOT NULL,
  `PartyPlotName` varchar(30) NOT NULL,
  `PartyPlotLocation` varchar(30) NOT NULL,
  `Capacity` int(11) NOT NULL,
  `Price` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `partyplot`
--

INSERT INTO `partyplot` (`PartyPlot_Id`, `EventId`, `PartyPlotName`, `PartyPlotLocation`, `Capacity`, `Price`) VALUES
(3, 8, 'Krishna', 'Ahmedabad', 50, 1500),
(5, 9, 'Radhe', 'Sp', 1000, 2000),
(6, 9, 'Vivah', 'Iskon', 1500, 2000),
(7, 9, 'Jarna', 'Odhav', 500, 1500),
(8, 10, 'Shiv', 'Vadaj', 800, 1200);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `banquethall`
--
ALTER TABLE `banquethall`
  ADD PRIMARY KEY (`BanquetHall_Id`);

--
-- Indexes for table `booking`
--
ALTER TABLE `booking`
  ADD PRIMARY KEY (`BookingId`);

--
-- Indexes for table `customer`
--
ALTER TABLE `customer`
  ADD PRIMARY KEY (`CustomerId`);

--
-- Indexes for table `event`
--
ALTER TABLE `event`
  ADD PRIMARY KEY (`EventId`);

--
-- Indexes for table `manager`
--
ALTER TABLE `manager`
  ADD PRIMARY KEY (`Manager_Id`);

--
-- Indexes for table `partyplot`
--
ALTER TABLE `partyplot`
  ADD PRIMARY KEY (`PartyPlot_Id`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `banquethall`
--
ALTER TABLE `banquethall`
  MODIFY `BanquetHall_Id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT for table `booking`
--
ALTER TABLE `booking`
  MODIFY `BookingId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=33;

--
-- AUTO_INCREMENT for table `customer`
--
ALTER TABLE `customer`
  MODIFY `CustomerId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=25;

--
-- AUTO_INCREMENT for table `event`
--
ALTER TABLE `event`
  MODIFY `EventId` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=13;

--
-- AUTO_INCREMENT for table `manager`
--
ALTER TABLE `manager`
  MODIFY `Manager_Id` int(20) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=42;

--
-- AUTO_INCREMENT for table `partyplot`
--
ALTER TABLE `partyplot`
  MODIFY `PartyPlot_Id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
