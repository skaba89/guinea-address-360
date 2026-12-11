BEGIN;
CREATE FUNCTION geo.check_review_submission() RETURNS trigger LANGUAGE plpgsql AS $$
BEGIN
 IF NOT EXISTS (SELECT 1 FROM geo.address a JOIN geo.road r ON r.id=a.road_id JOIN geo.entrance e ON e.id=a.entrance_id JOIN geo.building b ON b.id=e.building_id JOIN identity.account u ON u.id=NEW.submitted_by WHERE a.id=NEW.address_id AND r.territory_id=NEW.commune_id AND b.territory_id=NEW.commune_id AND u.commune_id=NEW.commune_id AND u.active AND u.role='agent') THEN
 RAISE EXCEPTION 'Invalid submission scope';
 END IF;
 RETURN NEW;
END $$;
CREATE TRIGGER review_submission_scope BEFORE INSERT OR UPDATE ON geo.review_submission FOR EACH ROW EXECUTE FUNCTION geo.check_review_submission();
COMMIT;
