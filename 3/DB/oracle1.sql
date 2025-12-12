CREATE OR REPLACE PROCEDURE delete_prestamo_p (
    p_noprestamo VARCHAR2
)
AS
    v_idsucursal VARCHAR2(5);
    v_region     VARCHAR2(2);
BEGIN
    SELECT idsucursal INTO v_idsucursal
    FROM prestamo_global
    WHERE noprestamo = p_noprestamo;

    SELECT region INTO v_region
    FROM sucursal_global
    WHERE idsucursal = v_idsucursal;

    IF v_region = 'A' THEN
        DELETE FROM prestamo WHERE noprestamo = p_noprestamo;
    ELSE
        EXECUTE IMMEDIATE '
            DELETE FROM prestamo@oracle2_link WHERE noprestamo = :1
        '
        USING p_noprestamo;
    END IF;
END;
/
