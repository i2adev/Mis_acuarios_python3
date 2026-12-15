"""
Autor:      Inigo Iturriagaetxebarria
Fecha:      15/09/2025
Comentarios:
    Módulo que contiene el DAO de la cuenta.
"""
import sqlite3

import bcrypt

from Main.Model.DAO.base_dao import BaseDAO
from Services.Database.database import DBManager
from Main.Model.Entities.cuenta_entity import CuentaEntity
from Services.Result.result import Result


class CuentaDAO(BaseDAO):
    """
    Clase que gestiona las operaciones en la base de datos de la entidad
    CuentaEntity.
    """

    def __init__(self):
        """ Constructor de clase. """

        self.db = DBManager()
        self.ent = None

    # ------------------------------------------------------------------
    def get_list(self) -> Result:
        pass

    # ------------------------------------------------------------------
    def get_list_combo(self) -> Result:
        """
        Obtiene una lista ligera para combos (ID y texto visible).
        Devuelve entidades con `num=None` y `observaciones=None`.
        """

        sql = (
            """
            SELECT    ID_USUARIO AS ID,
                      IFNULL(PRIMER_APELLIDO, '') || ' ' 
                          || IFNULL(SEGUNDO_APELLIDO, '') || ', ' 
                          || IFNULL(NOMBRE, '') AS VALUE
            FROM      CUENTA;
            """
        )

        try:
            with self.db.conn as con:
                cur = con.cursor()
                cur.execute(sql)
                rows = cur.fetchall()
                valores = [
                    CuentaEntity(
                        id=f["ID"],
                        nombre=f["VALUE"],
                    )
                    for f in rows
                ]
                return Result.success(valores)

        except sqlite3.IntegrityError as e:
            # traceback.print_exc()
            return Result.failure(f"[INTEGRITY ERROR]\n {e}")
        except sqlite3.OperationalError as e:
            # traceback.print_exc()
            return Result.failure(f"[OPERATIONAL ERROR]\n {e}")
        except sqlite3.ProgrammingError as e:
            # traceback.print_exc()
            return Result.failure(f"[PROGRAMMING ERROR]\n {e}")
        except sqlite3.DatabaseError as e:
            # traceback.print_exc()
            return Result.failure(f"[DATABASE ERROR]\n {e}")
        except sqlite3.Error as e:
            # traceback.print_exc()
            return Result.failure(f"[SQLITE ERROR]\n {e}")

    # ------------------------------------------------------------------
    def get_cuenta(self) -> Result:
        """
        Obtiene la cuenta
        :return: Una entidad de cuenta sin el password.
        """

        sql = (
            """
            SELECT ID_USUARIO,
                   NOMBRE,
                   PRIMER_APELLIDO,
                   SEGUNDO_APELLIDO,
                   NICK_USUARIO,
                   HAS_PASSWORD,
                   PASSWORD
            FROM   CUENTA;
            """
        )

        try:
            with self.db.conn as con:
                cur = con.cursor()
                cur.execute(sql)
                row = cur.fetchone()

                cuenta = CuentaEntity(
                    id=row["ID_USUARIO"],
                    nombre=row["NOMBRE"],
                    apellido1=row["PRIMER_APELLIDO"],
                    apellido2=row["SEGUNDO_APELLIDO"],
                    nick=row["NICK_USUARIO"],
                    has_password=row["HAS_PASSWORD"],
                    password=row["PASSWORD"]
                )

                return Result.success(cuenta)

        except sqlite3.IntegrityError as e:
            # traceback.print_exc()
            return Result.failure(f"[INTEGRITY ERROR]\n {e}")
        except sqlite3.OperationalError as e:
            # traceback.print_exc()
            return Result.failure(f"[OPERATIONAL ERROR]\n {e}")
        except sqlite3.ProgrammingError as e:
            # traceback.print_exc()
            return Result.failure(f"[PROGRAMMING ERROR]\n {e}")
        except sqlite3.DatabaseError as e:
            # traceback.print_exc()
            return Result.failure(f"[DATABASE ERROR]\n {e}")
        except sqlite3.Error as e:
            # traceback.print_exc()
            return Result.failure(f"[SQLITE ERROR]\n {e}")

    # ------------------------------------------------------------------
    def insert(self, ent: CuentaEntity) -> Result:
        """
        Inserta un nuevo registro y devuelve el ID generado.
        :param ent: Entidad derivada de BaseEntity
        """

        sql = (
            """
            INSERT INTO CUENTA    (NOMBRE, PRIMER_APELLIDO, SEGUNDO_APELLIDO, 
                                    NICK_USUARIO, HAS_PASSWORD, PASSWORD)
            VALUES                  (:nombre, :apellido1, :apellido2, :nick, 
                                    :has_p, :password);
            """
        )
        params = {
            "nombre": ent.nombre,
            "apellido1": ent.apellido1,
            "apellido2": ent.apellido2,
            "nick": ent.nick,
            "has_p": ent.has_password,
            "password": self.hash_password(ent.password) if
                self.hash_password else None
        }

        try:
            with self.db.conn as con:
                cur = con.execute(sql, params)
                return Result.success(cur.lastrowid)

        except sqlite3.IntegrityError as e:
            # traceback.print_exc()
            return Result.failure(f"[INTEGRITY ERROR]\n {e}")
        except sqlite3.OperationalError as e:
            # traceback.print_exc()
            return Result.failure(f"[OPERATIONAL ERROR]\n {e}")
        except sqlite3.ProgrammingError as e:
            # traceback.print_exc()
            return Result.failure(f"[PROGRAMMING ERROR]\n {e}")
        except sqlite3.DatabaseError as e:
            # traceback.print_exc()
            return Result.failure(f"[DATABASE ERROR]\n {e}")
        except sqlite3.Error as e:
            # traceback.print_exc()
            return Result.failure(f"[SQLITE ERROR]\n {e}")

    # ------------------------------------------------------------------
    def update(self, ent: CuentaEntity) -> Result:
        """
        Actualiza el registro en la base de datos. Devuelve el ID de la entidad
        modificada.
        :param ent: Entidad derivada de BaseEntity
        """

        sql = (
            """
            UPDATE CUENTA
            SET    NOMBRE = :nombre,
                   PRIMER_APELLIDO = :apellido1,
                   SEGUNDO_APELLIDO = :apellido2,
                   NICK_USUARIO = :nick,
                   HAS_PASSWORD = :has_p,
                   PASSWORD = :password
             WHERE ID_USUARIO = :id;
            """
        )
        params = {
            "id": ent.id,
            "nombre": ent.nombre,
            "apellido1": ent.apellido1,
            "apellido2": ent.apellido2,
            "nick": ent.nick,
            "has_p": ent.has_password,
            "password": self.hash_password(
                ent.password) if ent.has_password else None
        }

        try:
            with self.db.conn as con:
                cur = con.execute(sql, params)
                return Result.success(ent.id)

        except sqlite3.IntegrityError as e:
            # traceback.print_exc()
            return Result.failure(f"[INTEGRITY ERROR]\n {e}")
        except sqlite3.OperationalError as e:
            # traceback.print_exc()
            return Result.failure(f"[OPERATIONAL ERROR]\n {e}")
        except sqlite3.ProgrammingError as e:
            # traceback.print_exc()
            return Result.failure(f"[PROGRAMMING ERROR]\n {e}")
        except sqlite3.DatabaseError as e:
            # traceback.print_exc()
            return Result.failure(f"[DATABASE ERROR]\n {e}")
        except sqlite3.Error as e:
            # traceback.print_exc()
            return Result.failure(f"[SQLITE ERROR]\n {e}")

    # ------------------------------------------------------------------
    def delete(self, id_: int) -> Result:
        """
        Elimina el registro. Devuelve el ID de la entidad eliminada.
        :param id_: ID de la entidad a eliminar
        """
        sql = (
            """
            DELETE FROM CUENTA
            WHERE       ID_USUARIO = :id;
            """
        )
        params = {"id": id_}

        try:
            with self.db.conn as con:
                cur = con.execute(sql, params)
                return Result.success(id_)

        except sqlite3.IntegrityError as e:
            # traceback.print_exc()
            return Result.failure(f"[INTEGRITY ERROR]\n {e}")
        except sqlite3.OperationalError as e:
            # traceback.print_exc()
            return Result.failure(f"[OPERATIONAL ERROR]\n {e}")
        except sqlite3.ProgrammingError as e:
            # traceback.print_exc()
            return Result.failure(f"[PROGRAMMING ERROR]\n {e}")
        except sqlite3.DatabaseError as e:
            # traceback.print_exc()
            return Result.failure(f"[DATABASE ERROR]\n {e}")
        except sqlite3.Error as e:
            # traceback.print_exc()
            return Result.failure(f"[SQLITE ERROR]\n {e}")

    def get_validated_account(self, nick: str, pwd: str) -> Result:
        """
        Obtiene la cuenta con el nick especificado.
        :param nick: Nick de la cuenta
        :param pwd: Password dea la cuenta
        """

        sql = (
            """
            SELECT  ID_USUARIO AS ID,
                    NOMBRE AS NOMBRE,
                    PRIMER_APELLIDO AS APELLIDO1,
                    SEGUNDO_APELLIDO AS APELLIDO2,
                    NICK_USUARIO AS NICK,
                    HAS_PASSWORD AS HAS_PASSWORD,
                    PASSWORD AS PASSWORD
            FROM    CUENTA
            WHERE   NICK_USUARIO = :nick;
            """
        )
        params = {"nick": nick}

        try:
            with self.db.conn as con:
                cur = con.cursor()
                cur.execute(sql, params)
                row = cur.fetchone()

                if not row:
                    return Result.failure("ERROR DE AUTENTICACIÓN")

                cuenta = CuentaEntity(
                    id=row["ID"],
                    nombre=row["NOMBRE"],
                    apellido1=row["APELLIDO1"],
                    apellido2=row["APELLIDO2"],
                    nick=row["NICK"],
                    has_password=row["HAS_PASSWORD"],
                    password=row["PASSWORD"])

                # Validamos las credencfiales
                if self.verify_password(pwd, cuenta.password):
                    return Result.success(cuenta)
                else:
                    return Result.failure("ERROR DE AUTENTICACIÓN")

        except sqlite3.IntegrityError as e:
            # traceback.print_exc()
            return Result.failure(f"[INTEGRITY ERROR]\n {e}")
        except sqlite3.OperationalError as e:
            # traceback.print_exc()
            return Result.failure(f"[OPERATIONAL ERROR]\n {e}")
        except sqlite3.ProgrammingError as e:
            # traceback.print_exc()
            return Result.failure(f"[PROGRAMMING ERROR]\n {e}")
        except sqlite3.DatabaseError as e:
            # traceback.print_exc()
            return Result.failure(f"[DATABASE ERROR]\n {e}")
        except sqlite3.Error as e:
            # traceback.print_exc()
            return Result.failure(f"[SQLITE ERROR]\n {e}")

    def account_exists(self) -> Result:
        """
        Específica sí existe alguna cuenta.
        """

        sql = (
            """
            SELECT EXISTS (
                SELECT 1
                FROM CUENTA
            ) AS EXISTEN_REGISTROS;
            """
        )

        try:
            with self.db.conn as con:
                cur = con.cursor()
                cur.execute(sql)
                existe = bool(cur.fetchone()[0])
                return Result.success(existe)

        except sqlite3.IntegrityError as e:
            # traceback.print_exc()
            return Result.failure(f"[INTEGRITY ERROR]\n {e}")
        except sqlite3.OperationalError as e:
            # traceback.print_exc()
            return Result.failure(f"[OPERATIONAL ERROR]\n {e}")
        except sqlite3.ProgrammingError as e:
            # traceback.print_exc()
            return Result.failure(f"[PROGRAMMING ERROR]\n {e}")
        except sqlite3.DatabaseError as e:
            # traceback.print_exc()
            return Result.failure(f"[DATABASE ERROR]\n {e}")
        except sqlite3.Error as e:
            # traceback.print_exc()
            return Result.failure(f"[SQLITE ERROR]\n {e}")

    def hash_password(self, password: str) -> str | None:
        """
        Encripta la contraseña.
        :param password: Contraseña del usuario
        """

        # En caso de que no se haya insertado la contraseña
        if not password:
            return None

        # Se crea la encriptación
        salt = bcrypt.gensalt()
        return bcrypt.hashpw(password.encode("utf-8"), salt).decode("utf-8")

    def verify_password(self, password: str, hashed: str) -> bool:
        """
        Verifica la contraseña del usuario.
        :param password: Contraseña a verificar
        :param hashed: Contraseña almacenada
        """

        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
