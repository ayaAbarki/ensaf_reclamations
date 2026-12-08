#!/bin/sh
# Exécuté par l'image MySQL au tout premier démarrage (volume vide),
# après 01-schema.sql. Crée le compte de l'application avec les droits minimaux.
set -eu

mysql -uroot -p"$MYSQL_ROOT_PASSWORD" <<SQL
CREATE USER IF NOT EXISTS 'reclamations_app'@'%' IDENTIFIED BY '${MYSQL_APP_PASSWORD}';
GRANT SELECT, INSERT, UPDATE ON reclamations_db.utilisateurs  TO 'reclamations_app'@'%';
GRANT SELECT, INSERT, UPDATE ON reclamations_db.reclamations  TO 'reclamations_app'@'%';
GRANT SELECT, INSERT         ON reclamations_db.journal_audit TO 'reclamations_app'@'%';
SQL
