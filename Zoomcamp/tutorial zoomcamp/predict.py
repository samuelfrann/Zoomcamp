'''import pickle

model_file = 'model_C=1.0.bin'


with open(model_file, 'rb') as f_in:
    dv, model = pickle.load(f_in)


def predict(customer):
    x = dv.transform([customer])
    y_pred = model.predict_proba(x)[0,1]
    return y_pred

print('input', customer)
print('churn probability', y_pred)
'''