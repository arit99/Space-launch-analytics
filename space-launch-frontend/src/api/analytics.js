import axios from "axios";

const API = "http://localhost:8000/api";

export const getLaunchesPerYear = () => axios.get(`${API}/launches-per-year`);

export const getLaunchesByCountry = () =>
  axios.get(`${API}/launches-by-country`);

export const getLaunchesByVehicle = () =>
  axios.get(`${API}/launches-by-vehicle`);

export const getLaunchesByAgency = () => axios.get(`${API}/launches-by-agency`);

export const getLaunchesBySite = () => axios.get(`${API}/launches-by-site`);

export const getSuccessRateByYear = () =>
  axios.get(`${API}/success-rate-by-year`);

export const getSuccessRateByCountry = () =>
  axios.get(`${API}/success-rate-by-country`);

export const getCumulativeLaunches = () =>
  axios.get(`${API}/cumulative-launches`);
