-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: localhost
-- Tempo de geração: 07/06/2025 às 03:01
-- Versão do servidor: 10.4.32-MariaDB
-- Versão do PHP: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Banco de dados: `espi`
--

-- --------------------------------------------------------

--
-- Estrutura para tabela `area`
--

CREATE TABLE `area` (
  `id_area` int(11) NOT NULL,
  `nome_area` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estrutura para tabela `cargo`
--

CREATE TABLE `cargo` (
  `id_cargo` int(11) NOT NULL,
  `nome_cargo` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estrutura para tabela `coleta_dados`
--

CREATE TABLE `coleta_dados` (
  `id_coleta` int(11) NOT NULL,
  `id_funcionario` int(11) NOT NULL,
  `id_epi` int(11) NOT NULL,
  `data_evento` datetime NOT NULL,
  `tipo_evento` enum('retirada','devolucao') NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estrutura para tabela `epi`
--

CREATE TABLE `epi` (
  `id_epi` int(11) NOT NULL,
  `id_tipo_epi` int(11) NOT NULL,
  `ca` varchar(50) NOT NULL,
  `fabricante` varchar(150) NOT NULL,
  `marca` varchar(100) NOT NULL,
  `modelo` varchar(100) NOT NULL,
  `tamanho` varchar(50) NOT NULL,
  `data_fabricacao` date NOT NULL,
  `data_validade` date NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estrutura para tabela `funcionario`
--

CREATE TABLE `funcionario` (
  `id_funcionario` int(11) NOT NULL,
  `nome` varchar(150) NOT NULL,
  `data_efetivacao` date NOT NULL,
  `biometria` varbinary(512) DEFAULT NULL,
  `senha_hash` varchar(255) NOT NULL,
  `id_cargo` int(11) NOT NULL,
  `id_area` int(11) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

-- --------------------------------------------------------

--
-- Estrutura para tabela `tipo_epi`
--

CREATE TABLE `tipo_epi` (
  `id_tipo_epi` int(11) NOT NULL,
  `descricao` varchar(100) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Índices para tabelas despejadas
--

--
-- Índices de tabela `area`
--
ALTER TABLE `area`
  ADD PRIMARY KEY (`id_area`);

--
-- Índices de tabela `cargo`
--
ALTER TABLE `cargo`
  ADD PRIMARY KEY (`id_cargo`);

--
-- Índices de tabela `coleta_dados`
--
ALTER TABLE `coleta_dados`
  ADD PRIMARY KEY (`id_coleta`),
  ADD KEY `fk_coleta_funcionario` (`id_funcionario`),
  ADD KEY `fk_coleta_epi` (`id_epi`);

--
-- Índices de tabela `epi`
--
ALTER TABLE `epi`
  ADD PRIMARY KEY (`id_epi`),
  ADD KEY `fk_epi_tipo` (`id_tipo_epi`);

--
-- Índices de tabela `funcionario`
--
ALTER TABLE `funcionario`
  ADD PRIMARY KEY (`id_funcionario`),
  ADD KEY `fk_funcionario_cargo` (`id_cargo`),
  ADD KEY `fk_funcionario_area` (`id_area`);

--
-- Índices de tabela `tipo_epi`
--
ALTER TABLE `tipo_epi`
  ADD PRIMARY KEY (`id_tipo_epi`);

--
-- AUTO_INCREMENT para tabelas despejadas
--

--
-- AUTO_INCREMENT de tabela `area`
--
ALTER TABLE `area`
  MODIFY `id_area` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de tabela `cargo`
--
ALTER TABLE `cargo`
  MODIFY `id_cargo` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de tabela `coleta_dados`
--
ALTER TABLE `coleta_dados`
  MODIFY `id_coleta` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de tabela `epi`
--
ALTER TABLE `epi`
  MODIFY `id_epi` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de tabela `funcionario`
--
ALTER TABLE `funcionario`
  MODIFY `id_funcionario` int(11) NOT NULL AUTO_INCREMENT;

--
-- AUTO_INCREMENT de tabela `tipo_epi`
--
ALTER TABLE `tipo_epi`
  MODIFY `id_tipo_epi` int(11) NOT NULL AUTO_INCREMENT;

--
-- Restrições para tabelas despejadas
--

--
-- Restrições para tabelas `coleta_dados`
--
ALTER TABLE `coleta_dados`
  ADD CONSTRAINT `fk_coleta_epi` FOREIGN KEY (`id_epi`) REFERENCES `epi` (`id_epi`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_coleta_funcionario` FOREIGN KEY (`id_funcionario`) REFERENCES `funcionario` (`id_funcionario`) ON UPDATE CASCADE;

--
-- Restrições para tabelas `epi`
--
ALTER TABLE `epi`
  ADD CONSTRAINT `fk_epi_tipo` FOREIGN KEY (`id_tipo_epi`) REFERENCES `tipo_epi` (`id_tipo_epi`) ON UPDATE CASCADE;

--
-- Restrições para tabelas `funcionario`
--
ALTER TABLE `funcionario`
  ADD CONSTRAINT `fk_funcionario_area` FOREIGN KEY (`id_area`) REFERENCES `area` (`id_area`) ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_funcionario_cargo` FOREIGN KEY (`id_cargo`) REFERENCES `cargo` (`id_cargo`) ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
