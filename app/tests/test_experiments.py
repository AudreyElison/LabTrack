from datetime import datetime, timezone
from app.extensions import db
from app.models import Experiment

def test_create_experiment(app):
    with app.app_context():
        start_time = datetime(2026, 12, 11, 21, 28, tzinfo=timezone.utc)

        proteomics_diagnosis = Experiment(name='Proteomics Diagnosis', category='biochemistry',
                                          experiment_start_date=start_time, location='Lab A')

        db.session.add(proteomics_diagnosis)
        db.session.commit()

        saved_experiment = db.session.get(Experiment, proteomics_diagnosis.id)

        assert saved_experiment is not None
        assert saved_experiment.name == 'Proteomics Diagnosis'
        assert saved_experiment.experiment_start_date.replace(tzinfo=timezone.utc) == start_time
        assert saved_experiment.location == 'Lab A'

def test_update_experiment(app):
    with app.app_context():
        proteomics_diagnosis = Experiment(name='Proteomics Diagnosis', category='biochemistry',
                                          experiment_start_date=datetime(2026, 12, 11, 21, 28, tzinfo=timezone.utc),
                                          location='Lab A')

        db.session.add(proteomics_diagnosis)
        db.session.commit()

        proteomics_diagnosis.location = 'Lab B'
        db.session.commit()

        updated_experiment = db.session.get(Experiment, proteomics_diagnosis.id)

        assert updated_experiment.location == 'Lab B'
        assert updated_experiment.name == 'Proteomics Diagnosis'

def test_delete_experiment(app):
    with app.app_context():
        proteomics_diagnosis = Experiment(name='Proteomics Diagnosis', category='biochemistry',
                                          experiment_start_date=datetime(2026, 12, 11, 21, 28, tzinfo=timezone.utc),
                                          location='Lab A')

        db.session.add(proteomics_diagnosis)
        db.session.commit()

        experiment_id = proteomics_diagnosis.id

        db.session.delete(proteomics_diagnosis)
        db.session.commit()

        deleted_experiment = db.session.get(Experiment, experiment_id)

        assert deleted_experiment is None


def test_experiment_database_starts_empty(app):
    with app.app_context():
        experiment = db.session.query(Experiment).all()

        assert len(experiment) == 0